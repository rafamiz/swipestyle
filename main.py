import os
import random
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

import db

app = FastAPI(title="SwipeStyle")

db.init_db()

STATIC_DIR = Path(__file__).parent / "static"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


# ── Feed ─────────────────────────────────────────────────────────────────────

@app.get("/api/feed")
def get_feed(device_id: str, limit: int = 10):
    with db.get_conn() as conn:
        # Products already swiped
        swiped = {
            row["product_id"]
            for row in conn.execute(
                "SELECT product_id FROM swipes WHERE device_id = ?", (device_id,)
            ).fetchall()
        }

        # Categories liked (right or up)
        liked_cats = [
            row["category"]
            for row in conn.execute(
                """SELECT DISTINCT p.category
                   FROM swipes s
                   JOIN products p ON p.id = s.product_id
                   WHERE s.device_id = ? AND s.direction IN ('right','up')""",
                (device_id,),
            ).fetchall()
        ]
        liked_set = set(liked_cats)

        all_products = conn.execute(
            "SELECT id, ml_id, title, brand, price, image_url, category, product_url, thumbnail "
            "FROM products"
        ).fetchall()

    unseen = [p for p in all_products if p["id"] not in swiped]

    scored: list[tuple[int, dict]] = []
    for p in unseen:
        score = 2 if p["category"] in liked_set else 0
        scored.append((score, dict(p)))

    # Shuffle within same score groups
    high = [item for item in scored if item[0] > 0]
    low = [item for item in scored if item[0] == 0]
    random.shuffle(high)
    random.shuffle(low)
    ordered = [item[1] for item in (high + low)]

    return ordered[:limit]


# ── Swipe ─────────────────────────────────────────────────────────────────────

class SwipeBody(BaseModel):
    device_id: str
    product_id: int
    direction: str  # 'left' | 'right' | 'up'


@app.post("/api/swipe")
def post_swipe(body: SwipeBody):
    if body.direction not in ("left", "right", "up"):
        raise HTTPException(status_code=400, detail="Invalid direction")

    with db.get_conn() as conn:
        conn.execute(
            "INSERT INTO swipes (device_id, product_id, direction) VALUES (?, ?, ?)",
            (body.device_id, body.product_id, body.direction),
        )

        if body.direction == "right":
            conn.execute(
                "INSERT OR IGNORE INTO wishlist (device_id, product_id) VALUES (?, ?)",
                (body.device_id, body.product_id),
            )

        if body.direction == "up":
            conn.execute(
                "INSERT OR IGNORE INTO cart (device_id, product_id) VALUES (?, ?)",
                (body.device_id, body.product_id),
            )

    return {"ok": True}


# ── Cart ──────────────────────────────────────────────────────────────────────

@app.get("/api/cart")
def get_cart(device_id: str):
    with db.get_conn() as conn:
        rows = conn.execute(
            """SELECT p.id, p.title, p.price, p.image_url, p.product_url, p.thumbnail
               FROM cart c
               JOIN products p ON p.id = c.product_id
               WHERE c.device_id = ?
               ORDER BY c.added_at DESC""",
            (device_id,),
        ).fetchall()
    return [dict(r) for r in rows]


@app.delete("/api/cart/{product_id}")
def delete_cart(product_id: int, device_id: str):
    with db.get_conn() as conn:
        conn.execute(
            "DELETE FROM cart WHERE device_id = ? AND product_id = ?",
            (device_id, product_id),
        )
    return {"ok": True}


# ── Wishlist ──────────────────────────────────────────────────────────────────

@app.get("/api/wishlist")
def get_wishlist(device_id: str):
    with db.get_conn() as conn:
        rows = conn.execute(
            """SELECT p.id, p.title, p.price, p.image_url, p.product_url, p.thumbnail
               FROM wishlist w
               JOIN products p ON p.id = w.product_id
               WHERE w.device_id = ?
               ORDER BY w.added_at DESC""",
            (device_id,),
        ).fetchall()
    return [dict(r) for r in rows]


# ── Stats ─────────────────────────────────────────────────────────────────────

@app.get("/api/stats")
def get_stats(device_id: str):
    with db.get_conn() as conn:
        cart_count = conn.execute(
            "SELECT COUNT(*) as n FROM cart WHERE device_id = ?", (device_id,)
        ).fetchone()["n"]
        wishlist_count = conn.execute(
            "SELECT COUNT(*) as n FROM wishlist WHERE device_id = ?", (device_id,)
        ).fetchone()["n"]
    return {"cart_count": cart_count, "wishlist_count": wishlist_count}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8001))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)

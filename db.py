import sqlite3
from contextlib import contextmanager

DB_PATH = "swipestyle.db"


def init_db():
    with get_conn() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ml_id TEXT UNIQUE,
                title TEXT,
                brand TEXT,
                price REAL,
                image_url TEXT,
                category TEXT,
                product_url TEXT,
                thumbnail TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS swipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT NOT NULL,
                product_id INTEGER NOT NULL,
                direction TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS cart (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT NOT NULL,
                product_id INTEGER NOT NULL,
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(device_id, product_id)
            );

            CREATE TABLE IF NOT EXISTS wishlist (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT NOT NULL,
                product_id INTEGER NOT NULL,
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(device_id, product_id)
            );
        """)


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def insert_products(products: list[dict]) -> int:
    inserted = 0
    with get_conn() as conn:
        for p in products:
            try:
                conn.execute(
                    """INSERT OR IGNORE INTO products
                       (ml_id, title, brand, price, image_url, category, product_url, thumbnail)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        p.get("ml_id"),
                        p.get("title"),
                        p.get("brand"),
                        p.get("price"),
                        p.get("image_url"),
                        p.get("category"),
                        p.get("product_url"),
                        p.get("thumbnail"),
                    ),
                )
                if conn.execute("SELECT changes()").fetchone()[0]:
                    inserted += 1
            except Exception as e:
                print(f"Error inserting {p.get('ml_id')}: {e}")
    return inserted

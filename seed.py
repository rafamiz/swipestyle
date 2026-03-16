import httpx, sqlite3
from db import init_db, DB_PATH, get_conn

CATEGORIES = [
    "womens-dresses", "womens-tops", "womens-shoes", "womens-bags",
    "womens-jewellery", "mens-shirts", "mens-shoes", "mens-watches",
    "sunglasses", "tops"
]


def fetch_products():
    products = []
    for cat in CATEGORIES:
        r = httpx.get(f"https://dummyjson.com/products/category/{cat}?limit=30")
        if r.status_code == 200:
            for p in r.json().get("products", []):
                products.append({
                    "ml_id": f"DUMMY_{p['id']}",
                    "title": p["title"],
                    "brand": p.get("brand", ""),
                    "price": round(p["price"] * 1000),  # convert USD to ARS approx
                    "image_url": p.get("thumbnail", ""),
                    "category": cat,
                    "product_url": p.get("images", [""])[0] or p.get("thumbnail", ""),
                })
    return products


def main():
    print("Initializing database...")
    init_db()

    print("Clearing existing products...")
    with get_conn() as conn:
        conn.execute("DELETE FROM products")

    print("Fetching products from DummyJSON API...")
    products = fetch_products()
    print(f"Fetched {len(products)} products")

    for p in products[:5]:
        print(f"  - {p['title']} ({p['category']})")

    from db import insert_products
    inserted = insert_products(products)
    print(f"Inserted {inserted} new products into DB")


if __name__ == "__main__":
    main()

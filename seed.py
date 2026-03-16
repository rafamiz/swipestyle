from db import init_db, get_conn
from fashion_fetcher import fetch_all


def main():
    print("Initializing database...")
    init_db()

    print("Clearing existing products...")
    with get_conn() as conn:
        conn.execute("DELETE FROM products")

    products = fetch_all()
    print(f"Fetched {len(products)} products")

    for p in products[:5]:
        print(f"  - {p['title']} ({p['category']})")

    from db import insert_products
    inserted = insert_products(products)
    print(f"Inserted {inserted} new products into DB")


if __name__ == "__main__":
    main()

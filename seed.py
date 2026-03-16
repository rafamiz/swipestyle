import db
from ml_fetcher import fetch_products


def main():
    print("Initializing database...")
    db.init_db()

    print("Fetching products from MercadoLibre...")
    products = fetch_products()
    print(f"Fetched {len(products)} products from API")

    inserted = db.insert_products(products)
    print(f"Inserted {inserted} new products into DB")


if __name__ == "__main__":
    main()

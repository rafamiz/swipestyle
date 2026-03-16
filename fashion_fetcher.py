"""
Fashion product fetcher.
Sources:
  1. DummyJSON (dummyjson.com) - primary source, 194 products across all categories
  2. FakeStore API (fakestoreapi.com) - supplement clothing products
Combined total: 200+ products with real images.
"""
import httpx

DUMMYJSON_CATEGORIES = [
    "womens-dresses", "womens-shoes", "womens-bags", "womens-jewellery",
    "womens-watches", "mens-shirts", "mens-shoes", "mens-watches",
    "tops", "sunglasses", "beauty", "fragrances", "skin-care",
    "sports-accessories", "furniture", "home-decoration",
    "kitchen-accessories", "groceries", "mobile-accessories",
    "laptops", "smartphones", "tablets", "vehicle", "motorcycle",
]

FAKESTORE_CATEGORIES = ["women's clothing", "men's clothing", "jewelery"]

HEADERS = {"User-Agent": "Mozilla/5.0"}


def fetch_dummyjson() -> list[dict]:
    products = []
    seen_ids = set()
    with httpx.Client(headers=HEADERS, timeout=15) as client:
        for cat in DUMMYJSON_CATEGORIES:
            try:
                r = client.get(f"https://dummyjson.com/products/category/{cat}?limit=100")
                r.raise_for_status()
                for p in r.json().get("products", []):
                    pid = f"DUMMY_{p['id']}"
                    if pid in seen_ids:
                        continue
                    seen_ids.add(pid)
                    products.append({
                        "ml_id": pid,
                        "title": p["title"],
                        "brand": p.get("brand", ""),
                        "price": round(p["price"] * 1000),
                        "image_url": p.get("thumbnail", ""),
                        "category": cat,
                        "product_url": (p.get("images") or [""])[0] or p.get("thumbnail", ""),
                    })
            except Exception as e:
                print(f"  [warn] DummyJSON {cat}: {e}")
    return products


def fetch_fakestore() -> list[dict]:
    products = []
    with httpx.Client(headers=HEADERS, timeout=15) as client:
        for cat in FAKESTORE_CATEGORIES:
            try:
                r = client.get(f"https://fakestoreapi.com/products/category/{cat}")
                r.raise_for_status()
                for p in r.json():
                    products.append({
                        "ml_id": f"FAKE_{p['id']}",
                        "title": p["title"],
                        "brand": "",
                        "price": round(p["price"] * 1000),
                        "image_url": p.get("image", ""),
                        "category": p.get("category", cat),
                        "product_url": p.get("image", ""),
                    })
            except Exception as e:
                print(f"  [warn] FakeStore {cat}: {e}")
    return products


def fetch_all() -> list[dict]:
    print("Fetching from DummyJSON...")
    dummyjson = fetch_dummyjson()
    print(f"  -> {len(dummyjson)} products")

    print("Fetching from FakeStore API...")
    fakestore = fetch_fakestore()
    print(f"  -> {len(fakestore)} products")

    combined = dummyjson + fakestore
    print(f"Total: {len(combined)} products")
    return combined


if __name__ == "__main__":
    products = fetch_all()
    for p in products[:5]:
        print(f"  {p['ml_id']} | {p['title']} | ${p['price']/1000:.2f} | {p['image_url'][:60]}")

import httpx
import asyncio

ML_SEARCH_URL = "https://api.mercadolibre.com/sites/MLA/search"

CATEGORIES = [
    "MLA1430",  # Ropa y Accesorios
    "MLA1271",  # Ropa Mujer
    "MLA3637",  # Ropa Hombre
    "MLA1269",  # Calzado Mujer
    "MLA1268",  # Calzado Hombre
]


def normalize_image(thumbnail: str) -> str:
    """Replace -I.jpg with -O.jpg for a larger image."""
    if thumbnail:
        return thumbnail.replace("-I.jpg", "-O.jpg").replace("-I.webp", "-O.webp")
    return thumbnail


async def fetch_category(client: httpx.AsyncClient, category: str, total: int = 200) -> list[dict]:
    products = []
    offset = 0
    limit = 50

    while offset < total:
        try:
            resp = await client.get(
                ML_SEARCH_URL,
                params={"category": category, "limit": limit, "offset": offset},
                timeout=15,
            )
            resp.raise_for_status()
            data = resp.json()
            results = data.get("results", [])
            if not results:
                break

            for item in results:
                price = item.get("price", 0) or 0
                thumbnail = item.get("thumbnail", "")
                if price <= 0 or not thumbnail:
                    continue
                products.append({
                    "ml_id": item.get("id"),
                    "title": item.get("title"),
                    "brand": None,
                    "price": price,
                    "image_url": normalize_image(thumbnail),
                    "category": item.get("category_id", category),
                    "product_url": item.get("permalink"),
                    "thumbnail": thumbnail,
                })

            offset += limit
            if offset >= data.get("paging", {}).get("total", 0):
                break

        except Exception as e:
            print(f"Error fetching category {category} offset {offset}: {e}")
            break

    return products


async def fetch_all_products() -> list[dict]:
    async with httpx.AsyncClient() as client:
        tasks = [fetch_category(client, cat) for cat in CATEGORIES]
        results = await asyncio.gather(*tasks)

    seen = set()
    products = []
    for batch in results:
        for p in batch:
            if p["ml_id"] not in seen:
                seen.add(p["ml_id"])
                products.append(p)

    return products


def fetch_products() -> list[dict]:
    return asyncio.run(fetch_all_products())

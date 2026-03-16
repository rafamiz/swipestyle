# Task: Fix seed data — MercadoLibre blocks unauthenticated requests

## Problem
MercadoLibre API returns 403 for all requests without auth token. 

## Solution
Replace ml_fetcher.py with a static seed that generates 100 realistic Argentine fashion products.
Use real Argentine brand names, realistic prices in ARS, and Unsplash fashion photos.

## Rewrite seed.py to generate mock data directly (no API calls needed)

Generate 100 products with this structure:
```python
products = [
    {
        "ml_id": "MOCK001",
        "title": "Remera básica algodón",
        "brand": "Zara",
        "price": 15990,
        "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400",
        "category": "remeras",
        "product_url": "https://www.zara.com/ar/"
    },
    ...
]
```

Use these Argentine brands: Zara, H&M, Rapsodia, Vitamina, Akiabara, Kosiuko, Wrangler, Levis, Nike, Adidas, Puma, Roxy, Billabong, 47 Street, Mimo, Cheeky

Categories to cover (20 products each): remeras, pantalones, vestidos, calzado, accesorios

Use these Unsplash photo IDs for fashion (use format https://images.unsplash.com/photo-{ID}?w=400):
- Remeras: 1521572163474-6864f9cf17ab, 1503341504253-dff4815485f1, 1618354691373-d851c5c3a990
- Pantalones: 1542272604-787c3835535d, 1475178626620-a4d074967452, 1473966968600-fa801b869a1a
- Vestidos: 1496747754927-5d8b8e906c27, 1515372139399-b9dd8b8ab8e3, 1572804013309-59a88b7e92af
- Calzado: 1542291026-7eec264c27ff, 1491553895911-0055eca6402d, 1542291026-7eec264c27ff
- Accesorios: 1553062407-98eeb64c6a62, 1523779105320-d1cd346ff52b, 1584917865442-de89df76afd3

Generate 6-7 products per brand, varying:
- Titles: realistic product names in Spanish
- Prices: 8000-120000 ARS (realistic range)
- Images: rotate through the photo IDs per category

Also delete ml_fetcher.py since it's no longer needed.

## After fixing
1. python seed.py — should print "Inserted 100 new products into DB"
2. Start the server: use Start-Process to run in background: Start-Process python -ArgumentList "main.py" -WorkingDirectory "C:\Users\T14s\Projects\swipestyle" -WindowStyle Hidden
3. Wait 2 seconds, check http://localhost:8001 or whatever port it uses
4. git add -A && git commit -m "fix: replace ML API with mock Argentine fashion data"
5. openclaw system event --text "Done: SwipeStyle running with mock data, ready to test" --mode now

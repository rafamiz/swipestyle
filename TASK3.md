# Task: Get real MercadoLibre products without OAuth

## Problem
ML search API returns 403 without auth token. OAuth flow is complex.

## Solution: Use ML's public item search API with proper headers

Try these approaches in order until one works:

### Approach 1: search with access_token from app credentials
ML supports getting an access token via client_credentials for server-side apps in some cases.
Try: POST https://api.mercadolibre.com/oauth/token with form data:
  grant_type=client_credentials&client_id=3097572473969503&client_secret=v3bTJzQEWerKQxYid82dgHag92Efse6M

### Approach 2: Use ML item search API directly
Try these endpoints (no auth needed for some):
- https://api.mercadolibre.com/sites/MLA/search?q=remera+mujer&limit=50
- https://api.mercadolibre.com/sites/MLA/search?q=jean&limit=50
With headers: User-Agent, Accept, Referer: https://www.mercadolibre.com.ar

### Approach 3: Use ML's public browse API
- https://api.mercadolibre.com/highlights/MLA/category/MLA1430
- https://api.mercadolibre.com/categories/MLA1430/attributes

### Approach 4: Use Ropero API or any free fashion API
Search for free fashion/clothing APIs that don't require auth and have Argentine or Latin American products.

### Approach 5: Use real Argentinian e-commerce store APIs
Some Tiendanube stores have public JSON APIs:
- Try fetching https://www.rapsodia.com/api/catalog/search?q=remera
- Or other Argentine fashion brands

## What to build in ml_fetcher.py (or a new fetcher.py)
- Test each approach
- Use whichever works to fetch 100+ real clothing products
- Extract: title, price (ARS), image_url, product_url, brand/category
- Save to DB via seed.py

## After fixing
1. python seed.py — should print actual product titles, not mock data
2. git add -A && git commit -m "fix: real product data from working API"
3. openclaw system event --text "Done: SwipeStyle using real product data" --mode now

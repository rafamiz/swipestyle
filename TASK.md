# Task: Build SwipeStyle — Tinder for clothes MVP

## Overview
Mobile-first web app where users swipe through clothing products:
- Swipe RIGHT → like (save to wishlist)
- Swipe LEFT → skip
- Swipe UP → add to cart
- Powered by MercadoLibre Argentina product catalog
- Smart feed: learns from swipes and shows similar items

## Stack
- Backend: FastAPI (Python)
- DB: SQLite (file: swipestyle.db)
- Frontend: vanilla HTML/CSS/JS — NO frameworks
- Touch + mouse swipe via vanilla JS (no Hammer.js dependency)

## File structure to create
```
swipestyle/
  main.py          # FastAPI app + all API routes
  db.py            # SQLite helpers and schema
  ml_fetcher.py    # MercadoLibre API fetcher
  seed.py          # Fetches products from ML and populates DB
  static/
    index.html     # Swipe feed (main screen)
    cart.html      # Cart page
    wishlist.html  # Wishlist grid
    app.js         # Swipe logic + API calls
    style.css      # Mobile-first styles
  requirements.txt
  README.md
```

## DB Schema (db.py)

```sql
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
  direction TEXT NOT NULL,  -- 'left', 'right', 'up'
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
```

## MercadoLibre Fetcher (ml_fetcher.py)

Use MercadoLibre public API (no auth needed for search):
```
GET https://api.mercadolibre.com/sites/MLA/search?category=MLA1430&limit=50&offset=0
```
Category MLA1430 = Ropa y Accesorios Argentina

Fetch 200+ products across these categories:
- MLA1430 (Ropa y Accesorios)
- MLA1271 (Ropa Mujer)  
- MLA3637 (Ropa Hombre)
- MLA1269 (Calzado Mujer)
- MLA1268 (Calzado Hombre)

For each product extract:
- id → ml_id
- title → title
- price → price
- thumbnail → image_url (use thumbnail, replace -I.jpg with -O.jpg for bigger image)
- permalink → product_url
- category_id → category

Filter: only include products with price > 0 and a valid image.

## API Routes (main.py)

### GET /api/feed
Query params: device_id (string), limit (int, default 10)
Returns: list of products NOT yet swiped by device_id
Recommendation logic:
1. Get categories of products this device swiped RIGHT or UP
2. Score each unseen product: +2 if category matches liked, 0 otherwise
3. Add some randomness (shuffle within score groups)
4. Return top `limit` products

### POST /api/swipe
Body: {device_id, product_id, direction}
- Records swipe
- If direction == 'right': also insert into wishlist
- If direction == 'up': also insert into cart
Returns: {ok: true}

### GET /api/cart?device_id=X
Returns: list of cart items with product details

### DELETE /api/cart/{product_id}?device_id=X
Removes from cart

### GET /api/wishlist?device_id=X
Returns: wishlist items with product details

### GET /api/stats?device_id=X
Returns: {cart_count, wishlist_count} for badge counters

### Static files
Serve static/ directory at /static/
Serve index.html at /

## Frontend (static/)

### style.css
- CSS variables: --teal: #2d9d8f, --pink: #e74c8b, --dark: #1a1a2e
- Mobile-first, max-width 480px centered
- Card stack with depth: cards behind shown slightly scaled/offset
- Swipe overlay: green heart (right), red X (left), blue cart (up)
- Bottom nav with icons and badge counters
- Smooth transitions everywhere

### app.js
- On load: generate/get device_id from localStorage
- Fetch initial feed from /api/feed
- Implement touch swipe:
  - touchstart: record start position
  - touchmove: translate card, show overlay based on direction
  - touchend: if threshold met (>80px horizontal, >-80px vertical up), trigger swipe
- Implement mouse drag (same logic, mousedown/mousemove/mouseup)
- After swipe: POST to /api/swipe, animate card out, show next
- Pre-fetch more cards when stack < 3
- Update badge counters after each swipe

### index.html
- Full-screen card stack
- Each card: full-height product image, bottom gradient overlay with title+price
- Swipe hint icons (←❤️→ 🛒↑) shown subtly
- Bottom nav: 🔥 Explorar | ❤️ Wishlist | 🛒 Carrito

### cart.html + wishlist.html
- Grid of product cards (2 columns)
- Each card: image, title, price, action button
- Cart: "Comprar" button → opens product_url in new tab
- Wishlist: "Ver" button + "Agregar al carrito" button

## requirements.txt
```
fastapi
uvicorn
httpx
aiofiles
```

## seed.py
- Run ml_fetcher to get products
- Insert into DB
- Print: "Fetched X products"
- Run with: python seed.py

## README.md
```markdown
# SwipeStyle

## Setup
pip install -r requirements.txt
python seed.py
python main.py

## Open
http://localhost:8000
```

## After building
1. python -c "import ast; [ast.parse(open(f,encoding='utf-8').read()) or print(f,'OK') for f in ['main.py','db.py','ml_fetcher.py','seed.py']]"
2. git add -A && git commit -m "feat: SwipeStyle MVP with MercadoLibre catalog and swipe UX"

## Notify when done
openclaw system event --text "Done: SwipeStyle MVP built" --mode now

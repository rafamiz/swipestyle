import db

PHOTO = {
    "remeras":    ["1521572163474-6864f9cf17ab", "1503341504253-dff4815485f1", "1618354691373-d851c5c3a990"],
    "pantalones": ["1542272604-787c3835535d", "1475178626620-a4d074967452", "1473966968600-fa801b869a1a"],
    "vestidos":   ["1496747754927-5d8b8e906c27", "1515372139399-b9dd8b8ab8e3", "1572804013309-59a88b7e92af"],
    "calzado":    ["1542291026-7eec264c27ff", "1491553895911-0055eca6402d", "1542291026-7eec264c27ff"],
    "accesorios": ["1553062407-98eeb64c6a62", "1523779105320-d1cd346ff52b", "1584917865442-de89df76afd3"],
}

def img(cat, i):
    ids = PHOTO[cat]
    return f"https://images.unsplash.com/photo-{ids[i % len(ids)]}?w=400"

PRODUCTS = [
    # ── REMERAS (20) ──────────────────────────────────────────────────────────
    {"ml_id": "REM001", "title": "Remera básica algodón", "brand": "Zara", "price": 15990, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "REM002", "title": "Remera oversize estampada", "brand": "H&M", "price": 12500, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "REM003", "title": "Remera manga larga rayas", "brand": "Kosiuko", "price": 18900, "category": "remeras", "image_url": img("remeras", 2), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "REM004", "title": "Remera polo slim fit", "brand": "Wrangler", "price": 22000, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.wrangler.com.ar/"},
    {"ml_id": "REM005", "title": "Remera tie dye colores", "brand": "Roxy", "price": 14990, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www.roxy.com/ar/"},
    {"ml_id": "REM006", "title": "Remera deportiva dry-fit", "brand": "Nike", "price": 28000, "category": "remeras", "image_url": img("remeras", 2), "product_url": "https://www.nike.com/ar/"},
    {"ml_id": "REM007", "title": "Remera cuello en V modal", "brand": "Vitamina", "price": 17500, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "REM008", "title": "Remera bordada flores", "brand": "Rapsodia", "price": 24990, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "REM009", "title": "Remera básica pack x2", "brand": "Adidas", "price": 32000, "category": "remeras", "image_url": img("remeras", 2), "product_url": "https://www.adidas.com.ar/"},
    {"ml_id": "REM010", "title": "Remera estampado geométrico", "brand": "47 Street", "price": 11990, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "REM011", "title": "Remera cropped manga corta", "brand": "Akiabara", "price": 16500, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "REM012", "title": "Remera henley botones", "brand": "Levis", "price": 21000, "category": "remeras", "image_url": img("remeras", 2), "product_url": "https://www.levi.com/AR/"},
    {"ml_id": "REM013", "title": "Remera vintage desteñida", "brand": "Billabong", "price": 19500, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.billabong.com/es-ar/"},
    {"ml_id": "REM014", "title": "Remera manga 3/4 rayas finas", "brand": "Zara", "price": 18990, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "REM015", "title": "Remera algodón orgánico", "brand": "H&M", "price": 13990, "category": "remeras", "image_url": img("remeras", 2), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "REM016", "title": "Remera gráfica urbana", "brand": "Puma", "price": 25000, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.puma.com/ar/"},
    {"ml_id": "REM017", "title": "Remera sin mangas deporte", "brand": "Nike", "price": 22500, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www.nike.com/ar/"},
    {"ml_id": "REM018", "title": "Remera cuadros franela", "brand": "Wrangler", "price": 20000, "category": "remeras", "image_url": img("remeras", 2), "product_url": "https://www.wrangler.com.ar/"},
    {"ml_id": "REM019", "title": "Remera babydoll bordada", "brand": "Kosiuko", "price": 17990, "category": "remeras", "image_url": img("remeras", 0), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "REM020", "title": "Remera lino fresca verano", "brand": "Vitamina", "price": 19990, "category": "remeras", "image_url": img("remeras", 1), "product_url": "https://www.vitamina.com.ar/"},

    # ── PANTALONES (20) ───────────────────────────────────────────────────────
    {"ml_id": "PAN001", "title": "Jean skinny tiro alto", "brand": "Levis", "price": 42000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www.levi.com/AR/"},
    {"ml_id": "PAN002", "title": "Pantalón cargo bolsillos", "brand": "Zara", "price": 38500, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "PAN003", "title": "Jean wide leg denim azul", "brand": "H&M", "price": 35000, "category": "pantalones", "image_url": img("pantalones", 2), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "PAN004", "title": "Pantalón chino slim", "brand": "Wrangler", "price": 31000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www.wrangler.com.ar/"},
    {"ml_id": "PAN005", "title": "Jogging algodón modal", "brand": "Adidas", "price": 45000, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.adidas.com.ar/"},
    {"ml_id": "PAN006", "title": "Pantalón palazzo fluido", "brand": "Rapsodia", "price": 40000, "category": "pantalones", "image_url": img("pantalones", 2), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "PAN007", "title": "Jean mom fit vintage", "brand": "Akiabara", "price": 36000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "PAN008", "title": "Pantalón vestir recto", "brand": "Vitamina", "price": 44000, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "PAN009", "title": "Short jean deshilachado", "brand": "Kosiuko", "price": 28000, "category": "pantalones", "image_url": img("pantalones", 2), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "PAN010", "title": "Pantalón deportivo seco", "brand": "Nike", "price": 52000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www.nike.com/ar/"},
    {"ml_id": "PAN011", "title": "Jean bootcut clásico", "brand": "Levis", "price": 48000, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.levi.com/AR/"},
    {"ml_id": "PAN012", "title": "Pantalón lino verano", "brand": "Zara", "price": 33000, "category": "pantalones", "image_url": img("pantalones", 2), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "PAN013", "title": "Bermuda cargo militar", "brand": "H&M", "price": 27000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "PAN014", "title": "Jean straight tiro medio", "brand": "Wrangler", "price": 39000, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.wrangler.com.ar/"},
    {"ml_id": "PAN015", "title": "Jogging frisa invierno", "brand": "Puma", "price": 42000, "category": "pantalones", "image_url": img("pantalones", 2), "product_url": "https://www.puma.com/ar/"},
    {"ml_id": "PAN016", "title": "Pantalón cuero símil negro", "brand": "Rapsodia", "price": 65000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "PAN017", "title": "Jean relaxed 90s denim", "brand": "47 Street", "price": 34000, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "PAN018", "title": "Pantalón sastre cuadros", "brand": "Akiabara", "price": 55000, "category": "pantalones", "image_url": img("pantalones", 2), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "PAN019", "title": "Short deportivo running", "brand": "Adidas", "price": 31000, "category": "pantalones", "image_url": img("pantalones", 0), "product_url": "https://www.adidas.com.ar/"},
    {"ml_id": "PAN020", "title": "Jean flare bordado", "brand": "Kosiuko", "price": 46000, "category": "pantalones", "image_url": img("pantalones", 1), "product_url": "https://www.kosiuko.com/"},

    # ── VESTIDOS (20) ─────────────────────────────────────────────────────────
    {"ml_id": "VES001", "title": "Vestido midi floral verano", "brand": "Zara", "price": 48000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "VES002", "title": "Vestido corto lino blanco", "brand": "H&M", "price": 36000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "VES003", "title": "Vestido largo satén noche", "brand": "Vitamina", "price": 85000, "category": "vestidos", "image_url": img("vestidos", 2), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "VES004", "title": "Vestido camisero denim", "brand": "Rapsodia", "price": 52000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "VES005", "title": "Vestido wrap estampado", "brand": "Akiabara", "price": 44000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "VES006", "title": "Mini vestido punto acanalado", "brand": "Kosiuko", "price": 39000, "category": "vestidos", "image_url": img("vestidos", 2), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "VES007", "title": "Vestido plisado colores", "brand": "47 Street", "price": 42000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "VES008", "title": "Vestido maxi boho bordado", "brand": "Roxy", "price": 58000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www.roxy.com/ar/"},
    {"ml_id": "VES009", "title": "Vestido tubo bandeau negro", "brand": "Zara", "price": 46000, "category": "vestidos", "image_url": img("vestidos", 2), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "VES010", "title": "Vestido playero transparencias", "brand": "Billabong", "price": 38000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www.billabong.com/es-ar/"},
    {"ml_id": "VES011", "title": "Vestido entallado crepe", "brand": "Vitamina", "price": 72000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "VES012", "title": "Vestido crochet playa", "brand": "Roxy", "price": 45000, "category": "vestidos", "image_url": img("vestidos", 2), "product_url": "https://www.roxy.com/ar/"},
    {"ml_id": "VES013", "title": "Vestido floral manga larga", "brand": "H&M", "price": 34000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "VES014", "title": "Vestido asimétrico vuelo", "brand": "Rapsodia", "price": 68000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "VES015", "title": "Vestido lencero seda símil", "brand": "Akiabara", "price": 56000, "category": "vestidos", "image_url": img("vestidos", 2), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "VES016", "title": "Vestido mini strass fiesta", "brand": "Kosiuko", "price": 78000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "VES017", "title": "Vestido camisero lino", "brand": "Zara", "price": 43000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "VES018", "title": "Vestido punto manga globo", "brand": "47 Street", "price": 41000, "category": "vestidos", "image_url": img("vestidos", 2), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "VES019", "title": "Vestido largo lazada cintura", "brand": "Vitamina", "price": 62000, "category": "vestidos", "image_url": img("vestidos", 0), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "VES020", "title": "Vestido off-shoulder verano", "brand": "Billabong", "price": 47000, "category": "vestidos", "image_url": img("vestidos", 1), "product_url": "https://www.billabong.com/es-ar/"},

    # ── CALZADO (20) ──────────────────────────────────────────────────────────
    {"ml_id": "CAL001", "title": "Zapatillas urbanas blancas", "brand": "Nike", "price": 78000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www.nike.com/ar/"},
    {"ml_id": "CAL002", "title": "Zapatillas running boost", "brand": "Adidas", "price": 95000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.adidas.com.ar/"},
    {"ml_id": "CAL003", "title": "Botineta cuero marrón", "brand": "Rapsodia", "price": 72000, "category": "calzado", "image_url": img("calzado", 2), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "CAL004", "title": "Sandalias plataforma negras", "brand": "Vitamina", "price": 58000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "CAL005", "title": "Mocasín cuero genuino", "brand": "Akiabara", "price": 65000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "CAL006", "title": "Zapatillas skate clásicas", "brand": "Puma", "price": 68000, "category": "calzado", "image_url": img("calzado", 2), "product_url": "https://www.puma.com/ar/"},
    {"ml_id": "CAL007", "title": "Botas vaqueras texanas", "brand": "Wrangler", "price": 88000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www.wrangler.com.ar/"},
    {"ml_id": "CAL008", "title": "Ojotas playeras fluorescentes", "brand": "Roxy", "price": 18000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.roxy.com/ar/"},
    {"ml_id": "CAL009", "title": "Sneakers chunky plataforma", "brand": "Kosiuko", "price": 82000, "category": "calzado", "image_url": img("calzado", 2), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "CAL010", "title": "Zapatillas retro 90s", "brand": "Nike", "price": 110000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www.nike.com/ar/"},
    {"ml_id": "CAL011", "title": "Zapatos taco bloque madera", "brand": "Zara", "price": 56000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "CAL012", "title": "Zapatillas mesh transpirable", "brand": "Adidas", "price": 87000, "category": "calzado", "image_url": img("calzado", 2), "product_url": "https://www.adidas.com.ar/"},
    {"ml_id": "CAL013", "title": "Bota lluvia goma caña alta", "brand": "H&M", "price": 42000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "CAL014", "title": "Alpargatas yute artesanales", "brand": "47 Street", "price": 24000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "CAL015", "title": "Sandalia romana cuero", "brand": "Rapsodia", "price": 54000, "category": "calzado", "image_url": img("calzado", 2), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "CAL016", "title": "Zapatillas trail running", "brand": "Puma", "price": 92000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www.puma.com/ar/"},
    {"ml_id": "CAL017", "title": "Chelsea boots elástico lateral", "brand": "Zara", "price": 76000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "CAL018", "title": "Zapatillas lona espadrille", "brand": "Billabong", "price": 35000, "category": "calzado", "image_url": img("calzado", 2), "product_url": "https://www.billabong.com/es-ar/"},
    {"ml_id": "CAL019", "title": "Stiletto cuero negro taco fino", "brand": "Vitamina", "price": 69000, "category": "calzado", "image_url": img("calzado", 0), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "CAL020", "title": "Zapatillas air cushion blancas", "brand": "Adidas", "price": 105000, "category": "calzado", "image_url": img("calzado", 1), "product_url": "https://www.adidas.com.ar/"},

    # ── ACCESORIOS (20) ───────────────────────────────────────────────────────
    {"ml_id": "ACC001", "title": "Cartera bucket cuero camel", "brand": "Rapsodia", "price": 48000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "ACC002", "title": "Cinturón cuero trenzado", "brand": "Wrangler", "price": 18000, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www.wrangler.com.ar/"},
    {"ml_id": "ACC003", "title": "Gorro de lana pompón", "brand": "47 Street", "price": 12500, "category": "accesorios", "image_url": img("accesorios", 2), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "ACC004", "title": "Bolso tote canvas estampado", "brand": "H&M", "price": 22000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www2.hm.com/es_la/"},
    {"ml_id": "ACC005", "title": "Bufanda merino colores", "brand": "Akiabara", "price": 29000, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "ACC006", "title": "Lentes sol cat eye negro", "brand": "Kosiuko", "price": 15000, "category": "accesorios", "image_url": img("accesorios", 2), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "ACC007", "title": "Mochila urbana impermeable", "brand": "Roxy", "price": 45000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www.roxy.com/ar/"},
    {"ml_id": "ACC008", "title": "Aros argolla dorados XL", "brand": "Vitamina", "price": 8500, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "ACC009", "title": "Pañuelo seda floral", "brand": "Zara", "price": 14000, "category": "accesorios", "image_url": img("accesorios", 2), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "ACC010", "title": "Cap visera bordada logo", "brand": "Nike", "price": 19000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www.nike.com/ar/"},
    {"ml_id": "ACC011", "title": "Riñonera cuero símil negro", "brand": "Rapsodia", "price": 32000, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www.rapsodia.com/"},
    {"ml_id": "ACC012", "title": "Collar perlas statement", "brand": "Akiabara", "price": 21000, "category": "accesorios", "image_url": img("accesorios", 2), "product_url": "https://www.akiabara.com.ar/"},
    {"ml_id": "ACC013", "title": "Bolso clutch tejido rafia", "brand": "Vitamina", "price": 27000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www.vitamina.com.ar/"},
    {"ml_id": "ACC014", "title": "Gorra bucket pescador", "brand": "Billabong", "price": 16000, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www.billabong.com/es-ar/"},
    {"ml_id": "ACC015", "title": "Pulseras stack set x5", "brand": "47 Street", "price": 11000, "category": "accesorios", "image_url": img("accesorios", 2), "product_url": "https://www.47street.com.ar/"},
    {"ml_id": "ACC016", "title": "Mochila surfboard logo", "brand": "Roxy", "price": 52000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www.roxy.com/ar/"},
    {"ml_id": "ACC017", "title": "Sombrero paja ala ancha", "brand": "Kosiuko", "price": 23000, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www.kosiuko.com/"},
    {"ml_id": "ACC018", "title": "Lentes aviador espejados", "brand": "Adidas", "price": 18500, "category": "accesorios", "image_url": img("accesorios", 2), "product_url": "https://www.adidas.com.ar/"},
    {"ml_id": "ACC019", "title": "Cartera crossbody minimalista", "brand": "Zara", "price": 36000, "category": "accesorios", "image_url": img("accesorios", 0), "product_url": "https://www.zara.com/ar/"},
    {"ml_id": "ACC020", "title": "Cinturón elástico estampado", "brand": "H&M", "price": 9500, "category": "accesorios", "image_url": img("accesorios", 1), "product_url": "https://www2.hm.com/es_la/"},
]


def main():
    print("Initializing database...")
    db.init_db()

    print(f"Loading {len(PRODUCTS)} mock products...")
    inserted = db.insert_products(PRODUCTS)
    print(f"Inserted {inserted} new products into DB")


if __name__ == "__main__":
    main()

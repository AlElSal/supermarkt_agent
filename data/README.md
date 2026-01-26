# Grocery Price Comparison Database

A minimal, reproducible SQLite-based data layer for grocery price comparison.

## Overview

This data layer provides:
- **Product database** from OpenFoodFacts API (10k-50k products)
- **Store locations** (8 real Berlin supermarkets)
- **Simulated daily prices** (deterministic, realistic)

## Quick Start

### 1. Initialize Database

```bash
python cli.py init-db --db grocery.db
```

This creates:
- All database tables (schema.sql)
- 8 supermarket stores in Berlin (seed_stores.sql)

### 2. Ingest Products from OpenFoodFacts

```bash
python cli.py ingest-off --db grocery.db --pages 50 --page-size 1000
```

This fetches ~50,000 German products from the OpenFoodFacts API.

**Options:**
- `--pages`: Number of pages to fetch (default: 50)
- `--page-size`: Products per page (default: 1000)

### 3. Generate Simulated Prices

```bash
python cli.py simulate-prices --db grocery.db --date 2026-01-26 --per-store 10000 --seed 42
```

This generates realistic prices for each store.

**Options:**
- `--date`: Date for prices (YYYY-MM-DD, default: today)
- `--per-store`: Number of products per store (default: 10000)
- `--seed`: Random seed for deterministic generation (default: 42)

## Database Schema

### Tables

- **source_snapshot**: Tracks data ingestion runs
- **product**: Product metadata (GTIN, name, quantity, brands, categories)
- **product_tag**: Normalized tags (optional)
- **product_nutrition**: Nutrition facts (optional)
- **product_ingredients**: Ingredients and allergens (optional)
- **store**: Supermarket branch locations
- **store_price**: Daily prices per store per product

### Stores

8 real Berlin supermarkets:
- 3x LIDL (Lichterfelde, Lichterfelde Süd, Steglitz)
- 1x Kaufland (Lichterfelde)
- 2x EDEKA (Steglitz, Groß Lichterfelde)
- 2x ALDI Nord (Steglitz, Zehlendorf)

## Price Simulation

Prices are generated deterministically using:

1. **Category-based baselines**: Different price ranges for produce, dairy, beverages, etc.
2. **Chain multipliers**: 
   - ALDI Nord: 0.95x
   - LIDL: 0.97x
   - Kaufland: 1.00x
   - EDEKA: 1.07x
3. **Store-level noise**: ±3% random variation
4. **Promotions**: ~8% of products get 5-25% discount
5. **Base prices**: Calculated from quantity (EUR/kg or EUR/L when possible)

Same seed = same prices every time.

## Example Queries

### 1. Find cheapest store for a shopping list

```sql
WITH shopping_list AS (
  SELECT 'Milk' AS item
  UNION SELECT 'Eggs'
  UNION SELECT 'Butter'
),
matched_products AS (
  SELECT 
    sl.item,
    p.id AS product_id,
    p.product_name,
    p.quantity
  FROM shopping_list sl
  JOIN product p ON p.product_name LIKE '%' || sl.item || '%'
),
store_totals AS (
  SELECT 
    s.store_name,
    s.chain,
    COUNT(DISTINCT mp.item) AS items_found,
    SUM(sp.price_amount) AS total_cost,
    SUM(CASE WHEN sp.is_promo = 1 THEN 1 ELSE 0 END) AS promo_count
  FROM matched_products mp
  JOIN store_price sp ON sp.product_id = mp.product_id
  JOIN store s ON s.id = sp.store_id
  WHERE sp.date = '2026-01-26'
  GROUP BY s.id, s.store_name, s.chain
)
SELECT 
  store_name,
  chain,
  items_found,
  ROUND(total_cost, 2) AS total_cost,
  promo_count
FROM store_totals
ORDER BY items_found DESC, total_cost ASC
LIMIT 10;
```

### 2. Show matched items with details

```sql
SELECT 
  p.product_name,
  p.quantity,
  s.store_name,
  sp.price_amount,
  sp.base_price_amount,
  sp.base_price_unit,
  CASE WHEN sp.is_promo = 1 THEN '🔥 PROMO' ELSE '' END AS promo
FROM product p
JOIN store_price sp ON sp.product_id = p.id
JOIN store s ON s.id = sp.store_id
WHERE p.product_name LIKE '%Milk%'
  AND sp.date = '2026-01-26'
ORDER BY sp.price_amount ASC
LIMIT 20;
```

### 3. Top promotions for a store today

```sql
SELECT 
  p.product_name,
  p.brands,
  p.quantity,
  sp.price_amount,
  sp.base_price_amount,
  sp.base_price_unit
FROM store_price sp
JOIN product p ON p.id = sp.product_id
JOIN store s ON s.id = sp.store_id
WHERE s.store_name = 'LIDL Lichterfelde'
  AND sp.date = '2026-01-26'
  AND sp.is_promo = 1
ORDER BY sp.price_amount ASC
LIMIT 20;
```

### 4. Compare prices across stores for a specific product

```sql
SELECT 
  s.store_name,
  s.chain,
  sp.price_amount,
  sp.base_price_amount,
  sp.base_price_unit,
  CASE WHEN sp.is_promo = 1 THEN 'Yes' ELSE 'No' END AS on_promo
FROM store_price sp
JOIN store s ON s.id = sp.store_id
JOIN product p ON p.id = sp.product_id
WHERE p.product_name LIKE '%Butter%'
  AND sp.date = '2026-01-26'
ORDER BY sp.price_amount ASC;
```

## Files

- `schema.sql` - Database schema
- `seed_stores.sql` - Store seed data
- `cli.py` - Command-line interface
- `off_ingest.py` - OpenFoodFacts API client
- `price_simulator.py` - Price generation logic
- `README.md` - This file

## Dependencies

```bash
pip install requests
```

That's it! SQLite is built into Python.

## Full Example Workflow

```bash
# 1. Initialize database
python cli.py init-db --db grocery.db

# 2. Ingest 50,000 products
python cli.py ingest-off --db grocery.db --pages 50 --page-size 1000

# 3. Generate prices for 10,000 products per store
python cli.py simulate-prices --db grocery.db --date 2026-01-26 --per-store 10000 --seed 42

# 4. Query the database
sqlite3 grocery.db "SELECT COUNT(*) FROM product;"
sqlite3 grocery.db "SELECT COUNT(*) FROM store_price;"
```

## Notes

- **Deterministic**: Same seed produces same prices
- **Realistic**: Prices vary by category, chain, and include promotions
- **Scalable**: Can handle 50k+ products
- **Simple**: Pure Python + SQLite, no complex dependencies

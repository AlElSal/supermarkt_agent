# Quick Reference - SQLite Data Layer

## Setup (One-time)

```bash
cd data
pip install -r requirements.txt
```

## Commands

### 1. Initialize Database
```bash
python3 cli.py init-db --db grocery.db
```
Creates tables and seeds 8 Berlin stores.

### 2. Ingest Products
```bash
python3 cli.py ingest-off --db grocery.db --pages 50 --page-size 1000
```
Fetches ~50,000 products from OpenFoodFacts.

### 3. Generate Prices
```bash
python3 cli.py simulate-prices --db grocery.db --date 2026-01-26 --per-store 10000 --seed 42
```
Creates deterministic prices for 10,000 products per store.

## Quick Queries

### Count products
```bash
sqlite3 grocery.db "SELECT COUNT(*) FROM product;"
```

### Count prices
```bash
sqlite3 grocery.db "SELECT COUNT(*) FROM store_price;"
```

### List stores
```bash
sqlite3 grocery.db "SELECT chain, store_name FROM store;"
```

### Find cheapest milk
```bash
sqlite3 grocery.db "
SELECT s.store_name, p.product_name, sp.price_amount
FROM store_price sp
JOIN store s ON s.id = sp.store_id
JOIN product p ON p.id = sp.product_id
WHERE p.product_name LIKE '%Milk%'
ORDER BY sp.price_amount ASC
LIMIT 10;
"
```

## File Structure

```
data/
├── cli.py                    # Main CLI tool
├── off_ingest.py            # OpenFoodFacts API client
├── price_simulator.py       # Price generation logic
├── schema.sql               # Database schema
├── seed_stores.sql          # Store seed data
├── requirements.txt         # Python dependencies
├── README.md                # Full documentation
├── IMPLEMENTATION_SUMMARY.md # Implementation details
└── QUICK_REFERENCE.md       # This file
```

## Price Simulation Details

- **ALDI Nord**: 0.95x (cheapest)
- **LIDL**: 0.97x
- **Kaufland**: 1.00x (baseline)
- **EDEKA**: 1.07x (most expensive)
- **Promotions**: ~8% of products, 5-25% discount
- **Noise**: ±3% per store

## Full Workflow Example

```bash
# Complete setup from scratch
cd data

# 1. Install dependencies
pip install -r requirements.txt

# 2. Create database
python3 cli.py init-db --db grocery.db

# 3. Get products (takes ~5-10 minutes)
python3 cli.py ingest-off --db grocery.db --pages 50

# 4. Generate prices (takes ~1-2 minutes)
python3 cli.py simulate-prices --db grocery.db --per-store 10000 --seed 42

# 5. Query
sqlite3 grocery.db "SELECT COUNT(*) FROM product;"
sqlite3 grocery.db "SELECT COUNT(*) FROM store_price;"
```

Done! 🎉

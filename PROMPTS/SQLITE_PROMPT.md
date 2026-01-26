# SQLite Data Layer Prompt

Build a minimal, reproducible data layer for a grocery price-comparison project.

## Goals
1) Create an SQLite database that stores:
   - products (from OpenFoodFacts API)
   - supermarket branches (given addresses)
   - simulated daily prices per branch for many products (realistic enough)
2) Provide scripts/commands to:
   - initialize schema
   - ingest products from OFF (paged API)
   - generate deterministic simulated prices per branch
3) Keep it simple: no overengineering. Use clear modules and a CLI.

## Constraints
- Use SQLite (not Postgres).
- Deterministic generation: same seed => same prices.
- OFF provides product meta-data, not reliable prices. Prices MUST be simulated.
- Simulated prices should vary by supermarket and by category, and include occasional promotions.
- Data must be large enough to test ranking logic (e.g., 10k–50k products).

## Supermarket branches (insert exactly these)
- LIDL Lichterfelde - Wismarer Straße 35, 12207 Berlin-Lichterfelde
- LIDL Lichterfelde Süd - Hindenburgdamm 94, 12203 Berlin-Lichterfelde
- LIDL Steglitz - Schloßstraße 1, 12163 Berlin-Steglitz
- Kaufland Lichterfelde - Ostpreußendamm 60, 12207 Berlin-Lichterfelde
- EDEKA Center Steglitz - Schloßstraße 1, 12163 Berlin-Steglitz
- EDEKA Groß Lichterfelde - Ferdinandstraße 31-35, 12209 Berlin-Lichterfelde
- ALDI Nord Steglitz - Bismarckstraße 17, 12169 Berlin-Steglitz
- ALDI Nord Zehlendorf - Sundgauer Straße 83-85, 14169 Berlin-Zehlendorf

Store chains enum: LIDL, KAUFLAND, EDEKA, ALDI_NORD

## Deliverables
Create a `data/` folder with:
- `schema.sql` (SQLite schema)
- `seed_stores.sql` (insert stores)
- `cli.py` (python CLI with commands: init-db, ingest-off, simulate-prices)
- `off_ingest.py` (OFF client + transform + load)
- `price_simulator.py` (price generation logic)
- `README.md` (how to run end-to-end)

## SQLite schema (must be compatible with SQLite)
Implement these tables (adapt types to SQLite):

### provenance
- source_snapshot(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source_name TEXT NOT NULL,
  source_url TEXT,
  fetched_at TEXT DEFAULT (datetime('now')),
  query_params TEXT
)

### product core
- product(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  gtin TEXT UNIQUE,
  product_name TEXT,
  generic_name TEXT,
  quantity TEXT,
  brands TEXT,
  countries TEXT,
  stores TEXT,
  categories TEXT,
  created_at TEXT DEFAULT (datetime('now')),
  updated_at TEXT DEFAULT (datetime('now')),
  source_snapshot_id INTEGER REFERENCES source_snapshot(id)
)

### optional normalized tags
- product_tag(
  product_id INTEGER NOT NULL REFERENCES product(id) ON DELETE CASCADE,
  tag_type TEXT NOT NULL,
  tag TEXT NOT NULL,
  PRIMARY KEY(product_id, tag_type, tag)
)

### optional nutrition
- product_nutrition(
  product_id INTEGER PRIMARY KEY REFERENCES product(id) ON DELETE CASCADE,
  energy_kcal_100g REAL,
  fat_100g REAL,
  saturated_fat_100g REAL,
  carbs_100g REAL,
  sugars_100g REAL,
  fiber_100g REAL,
  protein_100g REAL,
  salt_100g REAL,
  nutriscore_grade TEXT
)

### optional ingredients
- product_ingredients(
  product_id INTEGER PRIMARY KEY REFERENCES product(id) ON DELETE CASCADE,
  ingredients_text TEXT,
  allergens TEXT,
  traces TEXT,
  additives TEXT
)

### stores (branches)
- store(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  chain TEXT NOT NULL,            -- LIDL/KAUFLAND/EDEKA/ALDI_NORD
  store_name TEXT NOT NULL,
  street TEXT NOT NULL,
  house_number TEXT NOT NULL,
  postal_code TEXT NOT NULL,
  city TEXT NOT NULL,
  country TEXT NOT NULL DEFAULT 'DE',
  lat REAL,                       -- optional for now, can be null
  lon REAL                        -- optional for now, can be null
)

### simulated daily prices (branch-based)
- store_price(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  store_id INTEGER NOT NULL REFERENCES store(id) ON DELETE CASCADE,
  product_id INTEGER NOT NULL REFERENCES product(id) ON DELETE CASCADE,
  date TEXT NOT NULL,             -- YYYY-MM-DD
  price_amount REAL NOT NULL,     -- package price
  currency TEXT NOT NULL DEFAULT 'EUR',
  base_price_amount REAL,         -- e.g. €/kg or €/L if derivable
  base_price_unit TEXT,           -- EUR_PER_KG or EUR_PER_L
  is_promo INTEGER NOT NULL DEFAULT 0,
  UNIQUE(store_id, product_id, date)
)

Add indexes for performance:
- idx_product_gtin
- idx_store_chain
- idx_store_price_store_date
- idx_store_price_product_date

## OFF ingestion (API)
Implement OFF ingestion from the OFF Search API with paging:
- page_size = 1000 (or lower if needed)
- increment page until no more products
- filter by countries in Europe (use a list of EU countries or "Europe" tag if feasible)
- keep only products with at least (gtin OR product_name)

Transform rules:
- drop empty/unusable products (no name AND no gtin)
- deduplicate by gtin (upsert)
- optionally normalize tags into product_tag (split categories/countries/stores by commas)

Persistence:
- create a `source_snapshot` row per ingestion run
- store `source_snapshot_id` in product rows

Upsert in SQLite:
- use `INSERT INTO ... ON CONFLICT(gtin) DO UPDATE SET ...`

## Price simulation (realistic enough, deterministic)
Generate prices for a given date (default: today) for N products per store (e.g., 5k–20k per store), using a seed.

Rules:
1) Category-based baseline:
   - Determine a coarse category from `categories` string (fallback: "misc").
   - Use category baseline price ranges (EUR) and typical units:
     - produce (fruit/veg): often base price EUR/kg
     - dairy: package price, sometimes base price EUR/kg
     - beverages: base price EUR/L when quantity indicates liters
     - snacks: package price
     - meat/fish: base price EUR/kg when possible
2) Chain price multipliers (typical):
   - ALDI_NORD: 0.95
   - LIDL: 0.97
   - KAUFLAND: 1.00
   - EDEKA: 1.07
3) Store-level noise:
   - small random noise +/- 3%
4) Promotions:
   - ~8% of products per store flagged promo
   - promo reduces price by 5%–25% (random within range)
5) Quantity parsing (best-effort, no overengineering):
   - Parse `quantity` text to infer weight/volume when possible (e.g., "500 g", "1 kg", "1.5 l", "330ml").
   - If weight/volume is parsed, compute base_price_amount:
     - EUR_PER_KG or EUR_PER_L
   - If not parsable, leave base_price null.

Output must populate `store_price` for each store.

## CLI requirements
`python cli.py init-db --db path/to/app.db`
- creates all tables from schema.sql
- inserts stores from seed_stores.sql

`python cli.py ingest-off --db path/to/app.db --pages 50 --page-size 1000 --seed-snapshot`
- ingests products from OFF, creates a source_snapshot

`python cli.py simulate-prices --db path/to/app.db --date 2026-01-26 --per-store 10000 --seed 42`
- generates store_price rows for each store for the date

## Example queries (include in README)
1) Cheapest store for a list of items (by product_name LIKE)
2) Show matched items with product_name, quantity, price_amount, base_price_amount
3) Top promos for a store today

## Quality bar
- Keep code readable and small.
- Provide deterministic behavior.
- Provide clear README commands to reproduce results.

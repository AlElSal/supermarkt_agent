-- SQLite Schema for Grocery Price Comparison Database

-- Provenance: track data sources
CREATE TABLE IF NOT EXISTS source_snapshot (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_name TEXT NOT NULL,
    source_url TEXT,
    fetched_at TEXT DEFAULT (datetime('now')),
    query_params TEXT
);

-- Product core table
CREATE TABLE IF NOT EXISTS product (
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
);

-- Normalized tags (optional)
CREATE TABLE IF NOT EXISTS product_tag (
    product_id INTEGER NOT NULL REFERENCES product(id) ON DELETE CASCADE,
    tag_type TEXT NOT NULL,
    tag TEXT NOT NULL,
    PRIMARY KEY(product_id, tag_type, tag)
);

-- Nutrition information (optional)
CREATE TABLE IF NOT EXISTS product_nutrition (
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
);

-- Ingredients information (optional)
CREATE TABLE IF NOT EXISTS product_ingredients (
    product_id INTEGER PRIMARY KEY REFERENCES product(id) ON DELETE CASCADE,
    ingredients_text TEXT,
    allergens TEXT,
    traces TEXT,
    additives TEXT
);

-- Store branches
CREATE TABLE IF NOT EXISTS store (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chain TEXT NOT NULL,
    store_name TEXT NOT NULL,
    street TEXT NOT NULL,
    house_number TEXT NOT NULL,
    postal_code TEXT NOT NULL,
    city TEXT NOT NULL,
    country TEXT NOT NULL DEFAULT 'DE',
    lat REAL,
    lon REAL
);

-- Simulated daily prices per store
CREATE TABLE IF NOT EXISTS store_price (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    store_id INTEGER NOT NULL REFERENCES store(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL REFERENCES product(id) ON DELETE CASCADE,
    date TEXT NOT NULL,
    price_amount REAL NOT NULL,
    currency TEXT NOT NULL DEFAULT 'EUR',
    base_price_amount REAL,
    base_price_unit TEXT,
    is_promo INTEGER NOT NULL DEFAULT 0,
    UNIQUE(store_id, product_id, date)
);

-- Performance indexes
CREATE INDEX IF NOT EXISTS idx_product_gtin ON product(gtin);
CREATE INDEX IF NOT EXISTS idx_store_chain ON store(chain);
CREATE INDEX IF NOT EXISTS idx_store_price_store_date ON store_price(store_id, date);
CREATE INDEX IF NOT EXISTS idx_store_price_product_date ON store_price(product_id, date);
CREATE INDEX IF NOT EXISTS idx_product_name ON product(product_name);
CREATE INDEX IF NOT EXISTS idx_product_categories ON product(categories);

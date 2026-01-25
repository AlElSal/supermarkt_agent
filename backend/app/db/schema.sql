CREATE TABLE IF NOT EXISTS supermarkets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chain TEXT NOT NULL,  -- KAUFLAND, LIDL, EDEKA, ALDI_NORD, NETTO
    name TEXT NOT NULL,
    street TEXT NOT NULL,
    house_number TEXT,
    postal_code TEXT NOT NULL,
    city TEXT NOT NULL,
    district TEXT,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_chain ON supermarkets(chain);
CREATE INDEX IF NOT EXISTS idx_location ON supermarkets(latitude, longitude);
CREATE INDEX IF NOT EXISTS idx_postal_code ON supermarkets(postal_code);

CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    supermarket_id INTEGER NOT NULL,
    product_id TEXT NOT NULL,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    unit TEXT NOT NULL,  -- kg, L, piece, g, ml
    base_price REAL,
    FOREIGN KEY (supermarket_id) REFERENCES supermarkets(id)
);

CREATE INDEX IF NOT EXISTS idx_supermarket_product ON products(supermarket_id, name);

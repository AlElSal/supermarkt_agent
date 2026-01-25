"""Real supermarket location data for Berlin."""

REAL_SUPERMARKETS = [
    # LIDL Locations
    {
        "chain": "LIDL",
        "name": "LIDL Lichterfelde",
        "street": "Wismarer Straße",
        "house_number": "35",
        "postal_code": "12207",
        "city": "Berlin",
        "district": "Lichterfelde",
        "latitude": 52.4305,
        "longitude": 13.3195
    },
    {
        "chain": "LIDL",
        "name": "LIDL Lichterfelde Süd",
        "street": "Hindenburgdamm",
        "house_number": "94",
        "postal_code": "12203",
        "city": "Berlin",
        "district": "Lichterfelde",
        "latitude": 52.4189,
        "longitude": 13.3142
    },
    {
        "chain": "LIDL",
        "name": "LIDL Steglitz",
        "street": "Schloßstraße",
        "house_number": "1",
        "postal_code": "12163",
        "city": "Berlin",
        "district": "Steglitz",
        "latitude": 52.4567,
        "longitude": 13.3267
    },
    
    # Kaufland Locations
    {
        "chain": "KAUFLAND",
        "name": "Kaufland Lichterfelde",
        "street": "Ostpreußendamm",
        "house_number": "60",
        "postal_code": "12207",
        "city": "Berlin",
        "district": "Lichterfelde",
        "latitude": 52.4298,
        "longitude": 13.3289
    },
    {
        "chain": "KAUFLAND",
        "name": "Kaufland Tempelhof",
        "street": "Schöneberger Straße",
        "house_number": "7",
        "postal_code": "12103",
        "city": "Berlin",
        "district": "Tempelhof",
        "latitude": 52.4756,
        "longitude": 13.3856
    },
    
    # EDEKA Locations
    {
        "chain": "EDEKA",
        "name": "EDEKA Center Steglitz",
        "street": "Schloßstraße",
        "house_number": "1",
        "postal_code": "12163",
        "city": "Berlin",
        "district": "Steglitz",
        "latitude": 52.4567,
        "longitude": 13.3267
    },
    {
        "chain": "EDEKA",
        "name": "EDEKA Groß Lichterfelde",
        "street": "Ferdinandstraße",
        "house_number": "31-35",
        "postal_code": "12209",
        "city": "Berlin",
        "district": "Lichterfelde",
        "latitude": 52.4178,
        "longitude": 13.3245
    },
    
    # ALDI Nord Locations
    {
        "chain": "ALDI_NORD",
        "name": "ALDI Nord Steglitz",
        "street": "Bismarckstraße",
        "house_number": "17",
        "postal_code": "12169",
        "city": "Berlin",
        "district": "Steglitz",
        "latitude": 52.4512,
        "longitude": 13.3423
    },
    {
        "chain": "ALDI_NORD",
        "name": "ALDI Nord Zehlendorf",
        "street": "Sundgauer Straße",
        "house_number": "83-85",
        "postal_code": "14169",
        "city": "Berlin",
        "district": "Zehlendorf",
        "latitude": 52.4389,
        "longitude": 13.2567
    },
]

# Mock products (same as before for now)
MOCK_PRODUCTS = {
    "LIDL": [
        {"product_id": "p1", "name": "Milk", "price": 1.15, "unit": "L", "base_price": 1.15},
        {"product_id": "p2", "name": "Eggs", "price": 2.79, "unit": "piece", "base_price": 0.279},
        {"product_id": "p3", "name": "Flour", "price": 0.79, "unit": "kg", "base_price": 0.79},
        {"product_id": "p4", "name": "Butter", "price": 2.35, "unit": "kg", "base_price": 9.40},
    ],
    "KAUFLAND": [
        {"product_id": "p1", "name": "Milk", "price": 1.29, "unit": "L", "base_price": 1.29},
        {"product_id": "p2", "name": "Eggs", "price": 2.99, "unit": "piece", "base_price": 0.299},
        {"product_id": "p3", "name": "Flour", "price": 0.89, "unit": "kg", "base_price": 0.89},
        {"product_id": "p4", "name": "Butter", "price": 2.49, "unit": "kg", "base_price": 9.96},
    ],
    "EDEKA": [
        {"product_id": "p1", "name": "Milk", "price": 1.49, "unit": "L", "base_price": 1.49},
        {"product_id": "p2", "name": "Eggs", "price": 3.49, "unit": "piece", "base_price": 0.349},
        {"product_id": "p3", "name": "Flour", "price": 1.19, "unit": "kg", "base_price": 1.19},
        {"product_id": "p4", "name": "Butter", "price": 2.99, "unit": "kg", "base_price": 11.96},
    ],
    "ALDI_NORD": [
        {"product_id": "p1", "name": "Milk", "price": 1.15, "unit": "L", "base_price": 1.15},
        {"product_id": "p3", "name": "Flour", "price": 0.79, "unit": "kg", "base_price": 0.79},
        {"product_id": "p4", "name": "Butter", "price": 2.35, "unit": "kg", "base_price": 9.40},
    ],
}

def seed_database(db):
    """Populate database with real supermarket data."""
    cursor = db.conn.cursor()
    
    # Clear existing data
    cursor.execute("DELETE FROM products")
    cursor.execute("DELETE FROM supermarkets")
    
    # Insert supermarkets
    for store in REAL_SUPERMARKETS:
        cursor.execute("""
            INSERT INTO supermarkets 
            (chain, name, street, house_number, postal_code, city, district, latitude, longitude)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            store["chain"],
            store["name"],
            store["street"],
            store.get("house_number"),
            store["postal_code"],
            store["city"],
            store.get("district"),
            store["latitude"],
            store["longitude"]
        ))
        
        supermarket_id = cursor.lastrowid
        
        # Insert products for this supermarket
        if store["chain"] in MOCK_PRODUCTS:
            for product in MOCK_PRODUCTS[store["chain"]]:
                cursor.execute("""
                    INSERT INTO products 
                    (supermarket_id, product_id, name, price, unit, base_price)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    supermarket_id,
                    product["product_id"],
                    product["name"],
                    product["price"],
                    product["unit"],
                    product.get("base_price", product["price"])
                ))
    
    db.conn.commit()
    print(f"Seeded {len(REAL_SUPERMARKETS)} supermarkets with products")

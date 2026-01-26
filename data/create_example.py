#!/usr/bin/env python3
"""Create an example database with sample products and prices."""

import sqlite3
import sys
from pathlib import Path
from price_simulator import PriceSimulator

def create_example_db(db_path: str = "example_grocery.db"):
    """Create a complete example database with products and prices."""
    
    print("🛒 Creating example grocery database...")
    print(f"   Database: {db_path}\n")
    
    # Remove existing database
    db_file = Path(db_path)
    if db_file.exists():
        db_file.unlink()
        print("   Removed existing database")
    
    # Create database
    conn = sqlite3.connect(db_path)
    
    # 1. Create schema
    print("1️⃣  Creating schema...")
    schema_path = Path(__file__).parent / "schema.sql"
    with open(schema_path) as f:
        conn.executescript(f.read())
    print("   ✅ Schema created\n")
    
    # 2. Seed stores
    print("2️⃣  Seeding stores...")
    seed_stores_path = Path(__file__).parent / "seed_stores.sql"
    with open(seed_stores_path) as f:
        conn.executescript(f.read())
    
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM store")
    store_count = cursor.fetchone()[0]
    print(f"   ✅ {store_count} stores seeded\n")
    
    # 3. Seed example products
    print("3️⃣  Seeding example products...")
    seed_products_path = Path(__file__).parent / "seed_products.sql"
    with open(seed_products_path) as f:
        conn.executescript(f.read())
    
    cursor.execute("SELECT COUNT(*) FROM product")
    product_count = cursor.fetchone()[0]
    print(f"   ✅ {product_count} products seeded\n")
    
    conn.commit()
    conn.close()
    
    # 4. Generate prices
    print("4️⃣  Generating prices...")
    simulator = PriceSimulator(db_path, seed=42)
    simulator.connect()
    
    total_prices = simulator.simulate_prices(
        date="2026-01-26",
        per_store=product_count,  # All products for each store
        verbose=False
    )
    
    simulator.close()
    print(f"   ✅ {total_prices} prices generated\n")
    
    # 5. Show summary
    print("📊 Database Summary:")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM store")
    stores = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM product")
    products = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM store_price")
    prices = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM store_price WHERE is_promo = 1")
    promos = cursor.fetchone()[0]
    
    print(f"   Stores:    {stores}")
    print(f"   Products:  {products}")
    print(f"   Prices:    {prices}")
    print(f"   Promos:    {promos}")
    
    conn.close()
    
    print(f"\n✅ Example database created: {db_path}")
    print("\n📝 Try these queries:")
    print(f'   sqlite3 {db_path} "SELECT * FROM store;"')
    print(f'   sqlite3 {db_path} "SELECT product_name, quantity FROM product LIMIT 10;"')
    print(f'   python3 example_queries.py {db_path}')
    

if __name__ == '__main__':
    db_path = sys.argv[1] if len(sys.argv) > 1 else "example_grocery.db"
    create_example_db(db_path)

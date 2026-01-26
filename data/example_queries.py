#!/usr/bin/env python3
"""Example queries for the grocery database."""

import sqlite3
import sys
from pathlib import Path


def print_section(title):
    """Print a section header."""
    print(f"\n{'='*80}")
    print(f"  {title}")
    print('='*80)


def run_example_queries(db_path: str):
    """Run example queries on the database."""
    
    if not Path(db_path).exists():
        print(f"❌ Database not found: {db_path}")
        print("   Run: python3 create_example.py")
        sys.exit(1)
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Query 1: List all stores
    print_section("1. All Stores")
    cursor.execute("""
        SELECT chain, store_name, street, house_number, postal_code, city
        FROM store
        ORDER BY chain, store_name
    """)
    
    for row in cursor.fetchall():
        print(f"{row['chain']:12} | {row['store_name']:30} | {row['street']} {row['house_number']}, {row['postal_code']} {row['city']}")
    
    # Query 2: Sample products
    print_section("2. Sample Products")
    cursor.execute("""
        SELECT product_name, quantity, brands, categories
        FROM product
        ORDER BY categories, product_name
        LIMIT 15
    """)
    
    for row in cursor.fetchall():
        brand = f"({row['brands']})" if row['brands'] else ""
        print(f"{row['product_name']:40} {brand:20} | {row['quantity']:10} | {row['categories'][:30]}")
    
    # Query 3: Cheapest milk across all stores
    print_section("3. Cheapest Milk (all stores)")
    cursor.execute("""
        SELECT 
            s.store_name,
            s.chain,
            p.product_name,
            p.quantity,
            sp.price_amount,
            sp.base_price_amount,
            sp.base_price_unit,
            CASE WHEN sp.is_promo = 1 THEN '🔥 PROMO' ELSE '' END as promo
        FROM store_price sp
        JOIN store s ON s.id = sp.store_id
        JOIN product p ON p.id = sp.product_id
        WHERE p.product_name LIKE '%Milch%'
        ORDER BY sp.price_amount ASC
        LIMIT 10
    """)
    
    for row in cursor.fetchall():
        base_price = f"{row['base_price_amount']:.2f} {row['base_price_unit']}" if row['base_price_amount'] else ""
        print(f"{row['store_name']:30} | €{row['price_amount']:5.2f} | {base_price:20} | {row['product_name']:40} {row['promo']}")
    
    # Query 4: Shopping list comparison
    print_section("4. Shopping List: Milk, Bread, Eggs, Butter")
    
    shopping_list = ['Milch', 'Brot', 'Eier', 'Butter']
    
    cursor.execute("""
        WITH shopping_items AS (
            SELECT 'Milch' AS item UNION
            SELECT 'Brot' UNION
            SELECT 'Eier' UNION
            SELECT 'Butter'
        ),
        matched_products AS (
            SELECT 
                si.item,
                p.id AS product_id,
                p.product_name,
                p.quantity
            FROM shopping_items si
            JOIN product p ON p.product_name LIKE '%' || si.item || '%'
            GROUP BY si.item, p.id
        ),
        store_totals AS (
            SELECT 
                s.id,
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
            total_cost,
            promo_count
        FROM store_totals
        ORDER BY items_found DESC, total_cost ASC
    """)
    
    print(f"{'Store':30} | {'Chain':12} | Items | Total  | Promos")
    print("-" * 80)
    for row in cursor.fetchall():
        print(f"{row['store_name']:30} | {row['chain']:12} | {row['items_found']}/4   | €{row['total_cost']:5.2f} | {row['promo_count']}")
    
    # Query 5: Best promotions today
    print_section("5. Top Promotions Today")
    cursor.execute("""
        SELECT 
            s.store_name,
            p.product_name,
            p.quantity,
            sp.price_amount,
            sp.base_price_amount,
            sp.base_price_unit
        FROM store_price sp
        JOIN store s ON s.id = sp.store_id
        JOIN product p ON p.id = sp.product_id
        WHERE sp.is_promo = 1
        ORDER BY sp.price_amount ASC
        LIMIT 15
    """)
    
    for row in cursor.fetchall():
        base_price = f"({row['base_price_amount']:.2f} {row['base_price_unit']})" if row['base_price_amount'] else ""
        print(f"🔥 {row['store_name']:30} | €{row['price_amount']:5.2f} {base_price:25} | {row['product_name']}")
    
    # Query 6: Price comparison for specific product
    print_section("6. Price Comparison: Butter")
    cursor.execute("""
        SELECT 
            s.store_name,
            s.chain,
            p.product_name,
            p.quantity,
            sp.price_amount,
            sp.base_price_amount,
            sp.base_price_unit,
            CASE WHEN sp.is_promo = 1 THEN 'Yes' ELSE 'No' END as on_promo
        FROM store_price sp
        JOIN store s ON s.id = sp.store_id
        JOIN product p ON p.id = sp.product_id
        WHERE p.product_name LIKE '%Butter%'
        ORDER BY sp.price_amount ASC
    """)
    
    for row in cursor.fetchall():
        base_price = f"{row['base_price_amount']:.2f} {row['base_price_unit']}" if row['base_price_amount'] else ""
        promo_mark = "🔥" if row['on_promo'] == 'Yes' else "  "
        print(f"{promo_mark} {row['store_name']:30} | {row['chain']:12} | €{row['price_amount']:5.2f} | {base_price:20}")
    
    # Summary statistics
    print_section("7. Database Statistics")
    
    cursor.execute("SELECT COUNT(*) FROM store")
    stores = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM product")
    products = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM store_price")
    prices = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM store_price WHERE is_promo = 1")
    promos = cursor.fetchone()[0]
    
    cursor.execute("SELECT AVG(price_amount) FROM store_price")
    avg_price = cursor.fetchone()[0]
    
    cursor.execute("SELECT MIN(price_amount), MAX(price_amount) FROM store_price")
    min_price, max_price = cursor.fetchone()
    
    print(f"Total Stores:      {stores}")
    print(f"Total Products:    {products}")
    print(f"Total Prices:      {prices}")
    print(f"Total Promotions:  {promos} ({promos/prices*100:.1f}%)")
    print(f"Average Price:     €{avg_price:.2f}")
    print(f"Price Range:       €{min_price:.2f} - €{max_price:.2f}")
    
    conn.close()
    print("\n" + "="*80 + "\n")


if __name__ == '__main__':
    db_path = sys.argv[1] if len(sys.argv) > 1 else "example_grocery.db"
    run_example_queries(db_path)

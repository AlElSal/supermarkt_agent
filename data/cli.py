#!/usr/bin/env python3
"""CLI for grocery price database management."""

import argparse
import sqlite3
import sys
from pathlib import Path
from datetime import date

from off_ingest import OFFIngestor
from price_simulator import PriceSimulator


def init_db(db_path: str):
    """Initialize database schema and seed stores."""
    print(f"Initializing database: {db_path}")
    
    # Create database and run schema
    conn = sqlite3.connect(db_path)
    
    # Read and execute schema
    schema_path = Path(__file__).parent / "schema.sql"
    with open(schema_path) as f:
        conn.executescript(f.read())
    
    # Read and execute seed data
    seed_path = Path(__file__).parent / "seed_stores.sql"
    with open(seed_path) as f:
        conn.executescript(f.read())
    
    conn.commit()
    conn.close()
    
    print("✅ Database initialized successfully")
    print("   - Schema created")
    print("   - 8 stores seeded")


def ingest_off(db_path: str, pages: int, page_size: int):
    """Ingest products from OpenFoodFacts API."""
    print(f"Ingesting products from OpenFoodFacts...")
    print(f"  Pages: {pages}")
    print(f"  Page size: {page_size}")
    
    ingestor = OFFIngestor(db_path)
    ingestor.connect()
    
    try:
        total = ingestor.ingest(pages=pages, page_size=page_size, verbose=True)
        print(f"\n✅ Ingested {total} products")
    finally:
        ingestor.close()


def simulate_prices(db_path: str, date_str: str, per_store: int, seed: int):
    """Simulate prices for products."""
    print(f"Simulating prices...")
    print(f"  Date: {date_str}")
    print(f"  Products per store: {per_store}")
    print(f"  Seed: {seed}")
    
    simulator = PriceSimulator(db_path, seed=seed)
    simulator.connect()
    
    try:
        total = simulator.simulate_prices(date=date_str, per_store=per_store, verbose=True)
        print(f"\n✅ Generated {total} prices")
    finally:
        simulator.close()


def main():
    parser = argparse.ArgumentParser(description="Grocery price database CLI")
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # init-db command
    init_parser = subparsers.add_parser('init-db', help='Initialize database schema and seed stores')
    init_parser.add_argument('--db', required=True, help='Path to SQLite database file')
    
    # ingest-off command
    ingest_parser = subparsers.add_parser('ingest-off', help='Ingest products from OpenFoodFacts')
    ingest_parser.add_argument('--db', required=True, help='Path to SQLite database file')
    ingest_parser.add_argument('--pages', type=int, default=50, help='Number of pages to fetch (default: 50)')
    ingest_parser.add_argument('--page-size', type=int, default=1000, help='Page size (default: 1000)')
    
    # simulate-prices command
    simulate_parser = subparsers.add_parser('simulate-prices', help='Simulate product prices')
    simulate_parser.add_argument('--db', required=True, help='Path to SQLite database file')
    simulate_parser.add_argument('--date', default=str(date.today()), help='Date for prices (YYYY-MM-DD, default: today)')
    simulate_parser.add_argument('--per-store', type=int, default=10000, help='Products per store (default: 10000)')
    simulate_parser.add_argument('--seed', type=int, default=42, help='Random seed (default: 42)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == 'init-db':
            init_db(args.db)
        elif args.command == 'ingest-off':
            ingest_off(args.db, args.pages, args.page_size)
        elif args.command == 'simulate-prices':
            simulate_prices(args.db, args.date, args.per_store, args.seed)
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

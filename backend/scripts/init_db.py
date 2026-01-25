#!/usr/bin/env python3
"""Initialize and seed the supermarket database."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.db.database import Database
from app.db.seed_data import seed_database

def main():
    print("Initializing supermarket database...")
    
    db = Database("supermarkt.db")
    db.connect()
    db.initialize_schema()
    
    print("Seeding database with real supermarket data...")
    seed_database(db)
    
    db.close()
    print("✅ Database initialized successfully!")

if __name__ == "__main__":
    main()

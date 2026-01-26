"""Deterministic price simulation for grocery products."""

import sqlite3
import random
import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime


class PriceSimulator:
    """Generates realistic, deterministic prices for products per store."""
    
    # Chain price multipliers (relative to baseline)
    CHAIN_MULTIPLIERS = {
        'ALDI_NORD': 0.95,
        'LIDL': 0.97,
        'KAUFLAND': 1.00,
        'EDEKA': 1.07
    }
    
    # Category baseline prices (EUR) and typical price ranges
    CATEGORY_BASELINES = {
        'produce': (1.50, 4.50),      # fruits, vegetables
        'dairy': (1.20, 3.50),         # milk, cheese, yogurt
        'beverages': (0.80, 2.50),     # water, juice, soda
        'snacks': (1.00, 3.00),        # chips, cookies, candy
        'meat': (5.00, 15.00),         # meat, fish
        'bakery': (1.50, 4.00),        # bread, pastries
        'frozen': (2.00, 5.00),        # frozen foods
        'pantry': (1.00, 4.00),        # pasta, rice, canned goods
        'misc': (2.00, 5.00)           # default
    }
    
    def __init__(self, db_path: str, seed: int = 42):
        self.db_path = db_path
        self.seed = seed
        self.conn = None
        self.rng = random.Random(seed)
        
    def connect(self):
        """Connect to database."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
            
    def categorize_product(self, categories: str, product_name: str) -> str:
        """Determine coarse category from categories string."""
        if not categories:
            categories = ""
        if not product_name:
            product_name = ""
            
        text = (categories + " " + product_name).lower()
        
        # Check for category keywords
        if any(kw in text for kw in ['fruit', 'vegetable', 'produce', 'fresh', 'organic']):
            return 'produce'
        elif any(kw in text for kw in ['milk', 'cheese', 'yogurt', 'dairy', 'butter', 'cream']):
            return 'dairy'
        elif any(kw in text for kw in ['water', 'juice', 'soda', 'beverage', 'drink', 'beer', 'wine']):
            return 'beverages'
        elif any(kw in text for kw in ['snack', 'chip', 'cookie', 'candy', 'chocolate', 'sweet']):
            return 'snacks'
        elif any(kw in text for kw in ['meat', 'fish', 'chicken', 'beef', 'pork', 'seafood']):
            return 'meat'
        elif any(kw in text for kw in ['bread', 'bakery', 'pastry', 'cake']):
            return 'bakery'
        elif any(kw in text for kw in ['frozen', 'ice cream']):
            return 'frozen'
        elif any(kw in text for kw in ['pasta', 'rice', 'canned', 'sauce', 'oil', 'spice']):
            return 'pantry'
        else:
            return 'misc'
            
    def parse_quantity(self, quantity: str) -> Tuple[Optional[float], Optional[str]]:
        """Parse quantity string to extract weight/volume.
        
        Returns: (amount, unit) where unit is 'kg' or 'l', or (None, None)
        """
        if not quantity:
            return None, None
            
        quantity = quantity.lower().strip()
        
        # Try to match patterns like "500 g", "1.5 kg", "330ml", "1 l"
        patterns = [
            (r'(\d+\.?\d*)\s*kg', 'kg', 1.0),
            (r'(\d+\.?\d*)\s*g', 'kg', 0.001),
            (r'(\d+\.?\d*)\s*l', 'l', 1.0),
            (r'(\d+\.?\d*)\s*ml', 'l', 0.001),
            (r'(\d+\.?\d*)\s*cl', 'l', 0.01),
        ]
        
        for pattern, unit, multiplier in patterns:
            match = re.search(pattern, quantity)
            if match:
                amount = float(match.group(1)) * multiplier
                return amount, unit
                
        return None, None
        
    def generate_base_price(self, category: str) -> float:
        """Generate a baseline price for a category."""
        min_price, max_price = self.CATEGORY_BASELINES.get(category, self.CATEGORY_BASELINES['misc'])
        return self.rng.uniform(min_price, max_price)
        
    def apply_chain_multiplier(self, price: float, chain: str) -> float:
        """Apply chain-specific price multiplier."""
        multiplier = self.CHAIN_MULTIPLIERS.get(chain, 1.0)
        return price * multiplier
        
    def apply_store_noise(self, price: float) -> float:
        """Apply small random noise (+/- 3%)."""
        noise = self.rng.uniform(-0.03, 0.03)
        return price * (1 + noise)
        
    def apply_promotion(self, price: float) -> Tuple[float, bool]:
        """Randomly apply promotion (8% chance, 5-25% discount)."""
        if self.rng.random() < 0.08:
            discount = self.rng.uniform(0.05, 0.25)
            return price * (1 - discount), True
        return price, False
        
    def calculate_base_price(self, package_price: float, quantity_amount: float, quantity_unit: str) -> Tuple[Optional[float], Optional[str]]:
        """Calculate base price (EUR/kg or EUR/L) if quantity is known."""
        if quantity_amount and quantity_unit:
            base_price = package_price / quantity_amount
            base_price_unit = f"EUR_PER_{quantity_unit.upper()}"
            return round(base_price, 2), base_price_unit
        return None, None
        
    def simulate_prices(self, date: str, per_store: int = 10000, verbose: bool = True):
        """Generate simulated prices for all stores on a given date."""
        cursor = self.conn.cursor()
        
        # Get all stores
        cursor.execute("SELECT id, chain, store_name FROM store")
        stores = cursor.fetchall()
        
        # Get products (limit to per_store for each store)
        cursor.execute("""
            SELECT id, product_name, categories, quantity
            FROM product
            WHERE gtin IS NOT NULL
            LIMIT ?
        """, (per_store,))
        products = cursor.fetchall()
        
        if verbose:
            print(f"Simulating prices for {len(stores)} stores x {len(products)} products on {date}")
            
        total_prices = 0
        
        for store in stores:
            store_id = store['id']
            chain = store['chain']
            store_name = store['store_name']
            
            if verbose:
                print(f"\n{store_name} ({chain})...")
                
            for product in products:
                product_id = product['id']
                product_name = product['product_name'] or ''
                categories = product['categories'] or ''
                quantity = product['quantity'] or ''
                
                # Determine category
                category = self.categorize_product(categories, product_name)
                
                # Generate base price
                base_price = self.generate_base_price(category)
                
                # Apply chain multiplier
                price = self.apply_chain_multiplier(base_price, chain)
                
                # Apply store-level noise
                price = self.apply_store_noise(price)
                
                # Apply promotion
                price, is_promo = self.apply_promotion(price)
                
                # Round to 2 decimals
                price = round(price, 2)
                
                # Parse quantity and calculate base price
                quantity_amount, quantity_unit = self.parse_quantity(quantity)
                base_price_amount, base_price_unit = self.calculate_base_price(price, quantity_amount, quantity_unit)
                
                # Insert into database
                cursor.execute("""
                    INSERT OR REPLACE INTO store_price (
                        store_id, product_id, date, price_amount, currency,
                        base_price_amount, base_price_unit, is_promo
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    store_id, product_id, date, price, 'EUR',
                    base_price_amount, base_price_unit, 1 if is_promo else 0
                ))
                
                total_prices += 1
                
            self.conn.commit()
            
            if verbose:
                print(f"  Generated {len(products)} prices")
                
        if verbose:
            print(f"\n✅ Price simulation complete: {total_prices} prices generated")
            
        return total_prices

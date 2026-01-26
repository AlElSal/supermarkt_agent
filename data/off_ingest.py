"""OpenFoodFacts API client and data ingestion."""

import requests
import sqlite3
from typing import Dict, List, Optional
import time


class OFFIngestor:
    """Handles ingestion of products from OpenFoodFacts API."""
    
    BASE_URL = "https://world.openfoodfacts.org/cgi/search.pl"
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = None
        
    def connect(self):
        """Connect to database."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
            
    def create_snapshot(self, query_params: str) -> int:
        """Create a source_snapshot record and return its ID."""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO source_snapshot (source_name, source_url, query_params)
            VALUES (?, ?, ?)
        """, ("OpenFoodFacts", self.BASE_URL, query_params))
        self.conn.commit()
        return cursor.lastrowid
        
    def fetch_products(self, page: int, page_size: int = 1000) -> Dict:
        """Fetch products from OFF API for a given page."""
        params = {
            'action': 'process',
            'json': 1,
            'page': page,
            'page_size': page_size,
            'tagtype_0': 'countries',
            'tag_contains_0': 'contains',
            'tag_0': 'germany',  # Focus on German products
            'fields': 'code,product_name,generic_name,quantity,brands,countries,stores,categories,nutriscore_grade,nutriments,ingredients_text,allergens,traces,additives_tags'
        }
        
        response = requests.get(self.BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
        
    def is_valid_product(self, product: Dict) -> bool:
        """Check if product has minimum required data."""
        gtin = product.get('code', '').strip()
        name = product.get('product_name', '').strip()
        return bool(gtin or name)
        
    def upsert_product(self, product: Dict, snapshot_id: int):
        """Insert or update a product in the database."""
        if not self.is_valid_product(product):
            return
            
        cursor = self.conn.cursor()
        
        # Extract basic product info
        gtin = product.get('code', '').strip() or None
        product_name = product.get('product_name', '').strip() or None
        generic_name = product.get('generic_name', '').strip() or None
        quantity = product.get('quantity', '').strip() or None
        brands = product.get('brands', '').strip() or None
        countries = product.get('countries', '').strip() or None
        stores = product.get('stores', '').strip() or None
        categories = product.get('categories', '').strip() or None
        
        # Upsert product
        cursor.execute("""
            INSERT INTO product (gtin, product_name, generic_name, quantity, brands, countries, stores, categories, source_snapshot_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(gtin) DO UPDATE SET
                product_name = COALESCE(excluded.product_name, product.product_name),
                generic_name = COALESCE(excluded.generic_name, product.generic_name),
                quantity = COALESCE(excluded.quantity, product.quantity),
                brands = COALESCE(excluded.brands, product.brands),
                countries = COALESCE(excluded.countries, product.countries),
                stores = COALESCE(excluded.stores, product.stores),
                categories = COALESCE(excluded.categories, product.categories),
                updated_at = datetime('now'),
                source_snapshot_id = excluded.source_snapshot_id
        """, (gtin, product_name, generic_name, quantity, brands, countries, stores, categories, snapshot_id))
        
        product_id = cursor.lastrowid
        
        # Insert nutrition data if available
        nutriments = product.get('nutriments', {})
        if nutriments:
            cursor.execute("""
                INSERT OR REPLACE INTO product_nutrition (
                    product_id, energy_kcal_100g, fat_100g, saturated_fat_100g,
                    carbs_100g, sugars_100g, fiber_100g, protein_100g, salt_100g, nutriscore_grade
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                product_id,
                nutriments.get('energy-kcal_100g'),
                nutriments.get('fat_100g'),
                nutriments.get('saturated-fat_100g'),
                nutriments.get('carbohydrates_100g'),
                nutriments.get('sugars_100g'),
                nutriments.get('fiber_100g'),
                nutriments.get('proteins_100g'),
                nutriments.get('salt_100g'),
                product.get('nutriscore_grade')
            ))
            
        # Insert ingredients data if available
        ingredients_text = product.get('ingredients_text', '').strip() or None
        allergens = product.get('allergens', '').strip() or None
        traces = product.get('traces', '').strip() or None
        additives = ','.join(product.get('additives_tags', [])) or None
        
        if any([ingredients_text, allergens, traces, additives]):
            cursor.execute("""
                INSERT OR REPLACE INTO product_ingredients (
                    product_id, ingredients_text, allergens, traces, additives
                ) VALUES (?, ?, ?, ?, ?)
            """, (product_id, ingredients_text, allergens, traces, additives))
            
    def ingest(self, pages: int = 50, page_size: int = 1000, verbose: bool = True) -> int:
        """Ingest products from OFF API."""
        query_params = f"pages={pages},page_size={page_size},countries=germany"
        snapshot_id = self.create_snapshot(query_params)
        
        total_ingested = 0
        
        for page in range(1, pages + 1):
            if verbose:
                print(f"Fetching page {page}/{pages}...")
                
            try:
                data = self.fetch_products(page, page_size)
                products = data.get('products', [])
                
                if not products:
                    if verbose:
                        print(f"No more products found at page {page}")
                    break
                    
                for product in products:
                    self.upsert_product(product, snapshot_id)
                    total_ingested += 1
                    
                self.conn.commit()
                
                if verbose:
                    print(f"  Ingested {len(products)} products (total: {total_ingested})")
                    
                # Rate limiting
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Error fetching page {page}: {e}")
                continue
                
        if verbose:
            print(f"\n✅ Ingestion complete: {total_ingested} products")
            
        return total_ingested

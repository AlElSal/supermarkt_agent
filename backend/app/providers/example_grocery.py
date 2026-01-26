"""Provider for the example grocery database with real products."""

from typing import List
import sqlite3
from pathlib import Path
from app.core.models import SupermarketId
from app.providers.base import SupermarketProvider, StoreBranch, ProviderProduct
from app.core.engine import calculate_distance


class ExampleGroceryProvider(SupermarketProvider):
    """Provider that reads from data/example_grocery.db"""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            # Default to data/example_grocery.db
            project_root = Path(__file__).parent.parent.parent.parent
            db_path = str(project_root / "data" / "example_grocery.db")
        self.db_path = db_path
    
    def get_branches(self, lat: float, lng: float, radius_km: float) -> List[StoreBranch]:
        """Get supermarket branches with products from example database."""
        
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            # Get all stores
            cursor.execute("""
                SELECT id, chain, store_name, street, house_number, postal_code, city, lat, lon
                FROM store
            """)
            
            branches = []
            
            for store_row in cursor.fetchall():
                # Calculate distance
                store_lat = store_row['lat'] or 52.5200  # Default to Berlin center if null
                store_lon = store_row['lon'] or 13.4050
                
                distance = calculate_distance(lat, lng, store_lat, store_lon)
                
                # Filter by radius
                if distance <= radius_km:
                    # Get products with prices for this store (latest date)
                    cursor.execute("""
                        SELECT 
                            p.id,
                            p.product_name,
                            p.quantity,
                            sp.price_amount,
                            sp.base_price_amount,
                            sp.base_price_unit
                        FROM store_price sp
                        JOIN product p ON p.id = sp.product_id
                        WHERE sp.store_id = ?
                        ORDER BY sp.date DESC
                    """, (store_row['id'],))
                    
                    products = []
                    for prod_row in cursor.fetchall():
                        # Determine unit from base_price_unit or quantity
                        unit = None
                        if prod_row['base_price_unit']:
                            # Extract unit from EUR_PER_KG or EUR_PER_L
                            if 'KG' in prod_row['base_price_unit']:
                                unit = 'kg'
                            elif 'L' in prod_row['base_price_unit']:
                                unit = 'L'
                        
                        # If no unit from base_price, try to extract from quantity
                        if not unit and prod_row['quantity']:
                            qty_lower = prod_row['quantity'].lower()
                            if 'kg' in qty_lower:
                                unit = 'kg'
                            elif 'l' in qty_lower or 'liter' in qty_lower:
                                unit = 'L'
                            elif 'g' in qty_lower and 'kg' not in qty_lower:
                                unit = 'g'
                            elif 'ml' in qty_lower:
                                unit = 'ml'
                            else:
                                unit = 'piece'
                        
                        if not unit:
                            unit = 'piece'
                        
                        products.append(ProviderProduct(
                            id=str(prod_row['id']),
                            name=prod_row['product_name'],
                            price=prod_row['price_amount'],
                            unit=unit,
                            base_price=prod_row['base_price_amount'] or prod_row['price_amount']
                        ))
                    
                    # Map chain to SupermarketId enum
                    chain_map = {
                        'LIDL': SupermarketId.LIDL,
                        'EDEKA': SupermarketId.EDEKA,
                        'KAUFLAND': SupermarketId.KAUFLAND,
                        'ALDI_NORD': SupermarketId.ALDI_NORD,
                        'NETTO': SupermarketId.NETTO
                    }
                    
                    chain = chain_map.get(store_row['chain'], SupermarketId.LIDL)
                    
                    # Create branch
                    branch = StoreBranch(
                        id=str(store_row['id']),
                        chain=chain,
                        name=store_row['store_name'],
                        lat=store_lat,
                        lng=store_lon,
                        products=products
                    )
                    
                    # Set address
                    branch.address = {
                        "street": store_row['street'],
                        "house_number": store_row['house_number'] or "",
                        "postal_code": store_row['postal_code'],
                        "city": store_row['city']
                    }
                    
                    branches.append(branch)
            
            return branches
            
        finally:
            conn.close()

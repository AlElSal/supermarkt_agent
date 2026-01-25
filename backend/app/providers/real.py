from typing import List
from app.core.models import SupermarketId
from app.providers.base import SupermarketProvider, StoreBranch, ProviderProduct
from app.db.database import Database
from app.core.engine import calculate_distance

class RealProvider(SupermarketProvider):
    def __init__(self, db_path: str = "supermarkt.db"):
        self.db_path = db_path
        # Initialize schema once on startup
        db = Database(self.db_path)
        db.connect()
        db.initialize_schema()
        db.close()
    
    def get_branches(self, lat: float, lng: float, radius_km: float) -> List[StoreBranch]:
        """Get real supermarket branches within radius."""
        # Create a new connection for this request (thread-safe)
        db = Database(self.db_path)
        db.connect()
        cursor = db.conn.cursor()
        
        try:
            # Get all supermarkets (we'll filter by distance in Python)
            cursor.execute("""
                SELECT id, chain, name, street, house_number, postal_code, city, district, latitude, longitude
                FROM supermarkets
            """)
            
            branches = []
            for row in cursor.fetchall():
                # Calculate distance
                distance = calculate_distance(lat, lng, row['latitude'], row['longitude'])
                
                # Filter by radius
                if distance <= radius_km:
                    # Get products for this supermarket
                    cursor.execute("""
                        SELECT product_id, name, price, unit, base_price
                        FROM products
                        WHERE supermarket_id = ?
                    """, (row['id'],))
                    
                    products = [
                        ProviderProduct(
                            id=p['product_id'],
                            name=p['name'],
                            price=p['price'],
                            unit=p['unit'],
                            base_price=p['base_price'] or p['price']
                        )
                        for p in cursor.fetchall()
                    ]
                    
                    # Create branch
                    branch = StoreBranch(
                        id=str(row['id']),
                        chain=SupermarketId(row['chain']),
                        name=row['name'],
                        lat=row['latitude'],
                        lng=row['longitude'],
                        products=products
                    )
                    
                    # Set address
                    branch.address = {
                        "street": row['street'],
                        "house_number": row['house_number'] or "",
                        "postal_code": row['postal_code'],
                        "city": f"{row['city']}-{row['district']}" if row['district'] else row['city']
                    }
                    
                    branches.append(branch)
            
            return branches
        finally:
            db.close()


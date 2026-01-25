from typing import List
from app.core.models import SupermarketId
from app.providers.base import SupermarketProvider, StoreBranch, ProviderProduct

class DemoProvider:
    def _generate_address(self, lat: float, lng: float, store_name: str):
        """Generate a realistic-looking address based on coordinates."""
        # Use coordinates to generate somewhat realistic street numbers
        # This is still mock data, but more believable
        street_num = int(abs((lat + lng) * 100) % 200) + 1
        postal_base = int(abs(lat * 1000) % 900) + 10100
        
        # Mock street names for different areas of Berlin
        streets = [
            "Alexanderstraße", "Friedrichstraße", "Unter den Linden",
            "Kurfürstendamm", "Potsdamer Straße", "Leipziger Straße",
            "Karl-Marx-Allee", "Schönhauser Allee", "Warschauer Straße"
        ]
        street = streets[hash(store_name) % len(streets)]
        
        # Berlin districts
        districts = [
            "Mitte", "Friedrichshain", "Kreuzberg", "Charlottenburg",
            "Prenzlauer Berg", "Neukölln", "Tempelhof", "Schöneberg"
        ]
        district = districts[int(abs(lat * lng * 1000) % len(districts))]
        
        return {
            "street": street,
            "house_number": str(street_num),
            "postal_code": str(postal_base),
            "city": f"Berlin-{district}"
        }
    
    def get_branches(self, lat: float, lng: float, radius_km: float) -> List[StoreBranch]:
        # Using the same mock data logic as before, but mapped to Python models
        # Demo: returns mock branches relative to given location
        
        # Helper to create mock products
        def milk(p): return ProviderProduct("p1", "Milk", p, "L", p)
        def eggs(p): return ProviderProduct("p2", "Eggs", p, "piece", p/10)
        def flour(p): return ProviderProduct("p3", "Flour", p, "kg", p)
        def butter(p): return ProviderProduct("p4", "Butter", p, "kg", p*4) # 250g pack usually
        def cheese(p): return ProviderProduct("p5", "Cheddar", p, "g", p*5) # 200g pack? 
        
        # Create branches with realistic coordinate offsets
        # 0.01 degrees ≈ 1.1 km at Berlin's latitude
        branches = []
        
        # Kaufland - ~0.5 km north-east
        kaufland_lat, kaufland_lng = lat + 0.005, lng + 0.005
        branches.append(StoreBranch(
            id="1", chain=SupermarketId.KAUFLAND, name="Kaufland City",
            lat=kaufland_lat, lng=kaufland_lng,
            products=[milk(1.29), eggs(2.99), flour(0.89), butter(2.49)]
        ))
        branches[-1].address = self._generate_address(kaufland_lat, kaufland_lng, "Kaufland")
        
        # ALDI Nord - ~0.3 km south-east
        aldi_lat, aldi_lng = lat - 0.003, lng + 0.002
        branches.append(StoreBranch(
            id="2", chain=SupermarketId.ALDI_NORD, name="ALDI Nord",
            lat=aldi_lat, lng=aldi_lng,
            products=[milk(1.15), flour(0.79), butter(2.35), cheese(1.99)]
        ))
        branches[-1].address = self._generate_address(aldi_lat, aldi_lng, "ALDI Nord")
        
        # Lidl - ~1.2 km north-west
        lidl_lat, lidl_lng = lat + 0.01, lng - 0.008
        branches.append(StoreBranch(
            id="3", chain=SupermarketId.LIDL, name="Lidl Markt",
            lat=lidl_lat, lng=lidl_lng,
            products=[milk(1.15), eggs(2.79), flour(0.79), butter(2.35), cheese(1.49)]
        ))
        branches[-1].address = self._generate_address(lidl_lat, lidl_lng, "Lidl")
        
        # EDEKA - ~0.3 km north-west
        edeka_lat, edeka_lng = lat + 0.002, lng - 0.002
        branches.append(StoreBranch(
            id="4", chain=SupermarketId.EDEKA, name="EDEKA Center",
            lat=edeka_lat, lng=edeka_lng,
            products=[milk(1.49), eggs(3.49), flour(1.19), butter(2.99), cheese(2.50)]
        ))
        branches[-1].address = self._generate_address(edeka_lat, edeka_lng, "EDEKA")
        
        return branches


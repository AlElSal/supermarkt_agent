from fastapi import APIRouter
from app.core.models import (
    EvaluateRequest, EvaluateResponse, EvaluateRequestEcho
)
from app.core.parser import parse_shopping_list
from app.providers.example_grocery import ExampleGroceryProvider
from app.core.engine import compare_supermarkets, calculate_distance

router = APIRouter()

# Example Grocery Provider Instance (uses data/example_grocery.db)
provider = ExampleGroceryProvider()


@router.post("/evaluate", response_model=EvaluateResponse)
def evaluate_shopping_list(request: EvaluateRequest):
    # 1. Parse Shopping List
    # The frontend is sending raw strings in list.
    # Our engine parser expects a newline separated string or we can adapt the parser.
    # Let's adapt the parser call. The parser takes a string block.
    # We can join the list items.
    
    full_text = "\n".join(request.shopping_list)
    parsed_items = parse_shopping_list(full_text)
    
    # 2. Resolve Location
    start_lat = 52.5200
    start_lon = 13.4050
    
    if request.location.coordinates:
        start_lat = request.location.coordinates.lat
        start_lon = request.location.coordinates.lon
    elif request.location.address:
        # Geocode the address using Nominatim (OpenStreetMap)
        import httpx
        import urllib.parse
        
        addr = request.location.address
        # Build address string
        address_parts = []
        if addr.street:
            street = f"{addr.street}"
            if addr.house_number:
                street += f" {addr.house_number}"
            address_parts.append(street)
        if addr.postal_code:
            address_parts.append(addr.postal_code)
        if addr.city:
            address_parts.append(addr.city)
        if addr.country:
            address_parts.append(addr.country)
        
        address_string = ", ".join(address_parts)
        
        # Call Nominatim API
        try:
            encoded_address = urllib.parse.quote(address_string)
            nominatim_url = f"https://nominatim.openstreetmap.org/search?q={encoded_address}&format=json&limit=1"
            
            with httpx.Client() as client:
                response = client.get(
                    nominatim_url,
                    headers={"User-Agent": "SupermarktAgent/1.0"},
                    timeout=5.0
                )
                
                if response.status_code == 200:
                    results = response.json()
                    if results and len(results) > 0:
                        start_lat = float(results[0]["lat"])
                        start_lon = float(results[0]["lon"])
                    else:
                        # Geocoding failed, keep default Berlin center
                        pass
        except Exception as e:
            # If geocoding fails, fall back to default coordinates
            print(f"Geocoding error: {e}")
            pass
         
        
    # 3. Retrieve Branches
    # The provider will return branches. We filter logic here or in provider.
    # The demo provider generates mock data relative to lat/lon.
    branches = provider.get_branches(start_lat, start_lon, request.radius_km)
    
    # Filter by enabled supermarkets
    enabled_ids = set([s.value for s in request.enabled_supermarkets])
    filtered_branches = [b for b in branches if b.chain.value in enabled_ids]
    
    # Calculate exact distance for display
    # (The provider might have returned them, but let's ensure it)
    for b in filtered_branches:
        if not hasattr(b, 'distance') or b.distance is None:
            # Need to patch the object or rely on it being dict-like? 
            # It's an object class StoreBranch.
            # But the engine uses it.
            # Let's stick to engine signature.
            pass

    # 4. Run Comparison
    response = compare_supermarkets(parsed_items, filtered_branches, request.mode)
    
    # 5. Fill in the Echo
    from app.core.models import Coordinates
    response.request_echo = EvaluateRequestEcho(
        radius_km=request.radius_km,
        enabled_supermarkets=request.enabled_supermarkets,
        mode=request.mode,
        resolved_location=Coordinates(lat=start_lat, lon=start_lon)
    )
    
    # 6. Fill in distances in result (if engine didn't)
    for store_res in response.stores:
        # Find branch to get coords
        branch = next((b for b in filtered_branches if b.id == store_res.store_id), None)
        if branch:
            dist = calculate_distance(start_lat, start_lon, branch.lat, branch.lng)
            store_res.distance_km = round(dist, 1)

    return response

from typing import List, Optional
from app.core.models import (
    ParsedItem, EvaluateRequest, CalculationMode, EvaluateResponse, 
    EvaluateRequestEcho, RankingResult, StoreResult, StoreAddress, 
    CoverageInfo, CostInfo, MatchedItem, MatchType, ProductMatch, 
    PriceUsed, PriceType, RankedStoreRef, SupermarketId, SubstituteSuggestion
)
from app.providers.base import StoreBranch, ProviderProduct

import math

def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees) using the Haversine formula.
    Returns distance in kilometers.
    """
    # Convert decimal degrees to radians
    lat1_rad, lon1_rad = math.radians(lat1), math.radians(lon1)
    lat2_rad, lon2_rad = math.radians(lat2), math.radians(lon2)
    
    # Haversine formula
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    a = math.sin(dlat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Radius of earth in kilometers
    r = 6371
    
    return c * r


def compare_supermarkets(shopping_list: List[ParsedItem], branches: List[StoreBranch], mode: CalculationMode, accepted_substitutes: List[dict] = None) -> EvaluateResponse:
    # ... logic implementation ...
    store_results = []
    
    for branch in branches:
        matched_items = []
        missing_items = []
        total_cost = 0.0
        
        # Create a quick lookup for products by name (fuzzy) for demo
        # Real implementation would be more sophisticated
        
        for item in shopping_list:
            item_name = item.name.lower()
            best_match: Optional[ProviderProduct] = None
            
            # Simple substring match
            for p in branch.products:
                if item_name in p.name.lower() or p.name.lower() in item_name:
                    best_match = p
                    break
            
            if best_match:
                # Quantity calculation (handle unit conversion simply)
                req_qty = item.quantity or 1.0
                match_qty = req_qty
                
                # Simple unit handling: g/ml to kg/L
                if item.unit in ['g', 'ml'] and best_match.unit in ['kg', 'L']:
                    match_qty = req_qty / 1000.0
                
                # Calculate cost
                # Logic: Use base price if available and we know weight, else package price * count?
                # For this demo: price is per package or unit as mock data implies
                # The mock data has price and unit.
                # If product unit is 'kg', price is per kg.
                # If product unit is 'L', price is per L.
                # If product unit is 'piece' or 'pack', price is per piece/pack.
                
                item_cost = best_match.price * match_qty # Assuming price matches the product unit
                
                total_cost += item_cost
                
                # Construct matched item response
                matched_items.append(MatchedItem(
                    shopping_list_item=item.original_text,
                    match_type=MatchType.EXACT, # Todo: handle substitutes
                    product=ProductMatch(
                        product_id=best_match.id,
                        product_name=best_match.name,
                        quantity=1.0, # This should be the offer quantity, not buying quantity
                        unit=best_match.unit
                    ),
                    price_used=PriceUsed(
                        amount=best_match.price,
                        currency="EUR",
                        price_type=PriceType.BASE_PRICE if best_match.unit in ['kg', 'L'] else PriceType.PACKAGE_PRICE,
                        base_price_unit="EUR_PER_" + best_match.unit.upper() if best_match.unit in ['kg', 'L'] else None
                    )
                ))
            else:
                missing_items.append(item.original_text)
                
        coverage_count = len(matched_items)
        total_items = len(shopping_list)
        
        store_results.append(StoreResult(
            store_id=branch.id,
            supermarket=branch.chain,
            store_name=branch.name,
            address=StoreAddress(**branch.address),
            distance_km=0.0, # Calculated outside or mock
            coverage=CoverageInfo(
                exact_count=coverage_count,
                substituted_count=0,
                total_count=total_items
            ),
            costs=CostInfo(
                total_cost=round(total_cost, 2),
                currency="EUR"
            ),
            matches=matched_items,
            missing_items=missing_items,
            substitute_suggestions=[]
        ))

    # Ranking Logic: Coverage Desc, then Cost Asc
    sorted_stores = sorted(store_results, key=lambda x: (-x.coverage.exact_count, x.costs.total_cost))
    
    ranking_summary = [
        RankedStoreRef(
            store_id=s.store_id,
            supermarket=s.supermarket,
            coverage_count=s.coverage.exact_count,
            total_cost=s.costs.total_cost
        ) for s in sorted_stores
    ]
    
    # Placeholder Echo
    echo = EvaluateRequestEcho(
        radius_km=0, enabled_supermarkets=[], mode=mode, resolved_location=None
    )
    
    return EvaluateResponse(
        request_echo=echo,
        rankings=RankingResult(by_coverage_then_cost=ranking_summary),
        stores=sorted_stores
    )

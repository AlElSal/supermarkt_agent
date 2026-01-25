"""
Verification script for refactored backend structure.
Tests the core logic without starting the FastAPI server.
"""

import sys
sys.path.insert(0, '/Users/aes/coding/supermarkt_agent/backend')

from app.core.parser import parse_shopping_list
from app.providers.demo import DemoProvider
from app.core.engine import compare_supermarkets
from app.core.models import CalculationMode

def main():
    print("=" * 60)
    print("BACKEND REFACTORING VERIFICATION")
    print("=" * 60)
    
    # Test 1: Parser
    print("\n1. Testing Parser...")
    test_list = """500g Flour
2 Milk
Eggs
1kg Butter"""
    
    parsed = parse_shopping_list(test_list)
    print(f"   Parsed {len(parsed)} items:")
    for item in parsed:
        print(f"   - {item.name} ({item.quantity} {item.unit if item.unit else 'N/A'})")
    
    assert len(parsed) == 4, "Should parse 4 items"
    assert parsed[0].name == "Flour", "First item should be Flour"
    assert parsed[0].quantity == 500.0, "Flour quantity should be 500"
    assert parsed[0].unit == "g", "Flour unit should be g"
    print("   ✓ Parser working correctly")
    
    # Test 2: Provider
    print("\n2. Testing Demo Provider...")
    provider = DemoProvider()
    branches = provider.get_branches(52.5200, 13.4050, 5.0)
    print(f"   Retrieved {len(branches)} branches:")
    for branch in branches:
        print(f"   - {branch.name} ({branch.chain.value}): {len(branch.products)} products")
    
    assert len(branches) > 0, "Should return at least one branch"
    assert all(hasattr(b, 'products') for b in branches), "All branches should have products"
    print("   ✓ Provider working correctly")
    
    # Test 3: Comparison Engine
    print("\n3. Testing Comparison Engine...")
    result = compare_supermarkets(parsed, branches, CalculationMode.EXACT_ONLY)
    
    print(f"   Evaluated {len(result.stores)} stores")
    print(f"   Rankings:")
    for i, rank in enumerate(result.rankings.by_coverage_then_cost[:3], 1):
        print(f"   {i}. {rank.supermarket.value}: {rank.coverage_count} items, €{rank.total_cost:.2f}")
    
    assert len(result.stores) > 0, "Should have store results"
    assert len(result.rankings.by_coverage_then_cost) > 0, "Should have rankings"
    print("   ✓ Engine working correctly")
    
    # Test 4: Detailed Store Results
    print("\n4. Checking Store Details...")
    top_store = result.stores[0]
    print(f"   Top store: {top_store.store_name}")
    print(f"   Coverage: {top_store.coverage.exact_count}/{top_store.coverage.total_count}")
    print(f"   Total cost: €{top_store.costs.total_cost}")
    print(f"   Matches: {len(top_store.matches)}")
    print(f"   Missing: {len(top_store.missing_items)}")
    
    if top_store.matches:
        print(f"\n   Sample match:")
        match = top_store.matches[0]
        print(f"   - Item: {match.shopping_list_item}")
        print(f"   - Product: {match.product.product_name}")
        print(f"   - Price: €{match.price_used.amount}")
    
    print("   ✓ Store details complete")
    
    print("\n" + "=" * 60)
    print("ALL TESTS PASSED ✓")
    print("Backend refactoring successful!")
    print("=" * 60)

if __name__ == "__main__":
    main()

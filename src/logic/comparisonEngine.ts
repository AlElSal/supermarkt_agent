import type { ShoppingItem } from './listParser';
import type { SupermarketBranch, Product } from './supermarketData';

export interface ComparisonResult {
    branch: SupermarketBranch;
    coverage: number;
    totalCost: number;
    matchedItems: { shoppingItem: ShoppingItem; product: Product }[];
    missingItems: ShoppingItem[];
}

export const compareSupermarkets = (
    shoppingList: ShoppingItem[],
    branches: SupermarketBranch[]
): ComparisonResult[] => {
    const results = branches.map(branch => {
        const matchedItems: { shoppingItem: ShoppingItem; product: Product }[] = [];
        const missingItems: ShoppingItem[] = [];
        let totalCost = 0;

        shoppingList.forEach(item => {
            // Very simple fuzzy match for demo
            const product = branch.products.find(p =>
                p.name.toLowerCase().includes(item.name.toLowerCase()) ||
                item.name.toLowerCase().includes(p.name.toLowerCase())
            );

            if (product) {
                matchedItems.push({ shoppingItem: item, product });
                // Normalize quantity
                let quantity = item.quantity || 1;
                if (item.unit === 'g' && product.unit === 'kg') {
                    quantity = quantity / 1000;
                } else if (item.unit === 'ml' && product.unit === 'L') {
                    quantity = quantity / 1000;
                }

                totalCost += product.price * quantity;
            } else {
                missingItems.push(item);
            }
        });

        return {
            branch,
            coverage: matchedItems.length / shoppingList.length,
            totalCost,
            matchedItems,
            missingItems,
        };
    });

    // Sort by coverage (descending), then by total cost (ascending)
    return results.sort((a, b) => {
        if (b.coverage !== a.coverage) {
            return b.coverage - a.coverage;
        }
        return a.totalCost - b.totalCost;
    });
};

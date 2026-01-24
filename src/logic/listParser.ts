export interface ShoppingItem {
    name: string;
    quantity?: number;
    unit?: string;
    originalText: string;
}

export const parseShoppingList = (text: string): ShoppingItem[] => {
    return text
        .split('\n')
        .map(line => line.trim())
        .filter(line => line.length > 0)
        .map(line => {
            // Basic regex to match something like "500g Flour" or "2 Milk"
            const match = line.match(/^(\d+(?:[.,]\d+)?)\s*([a-zA-Z]*)\s+(.*)$/);

            if (match) {
                return {
                    quantity: parseFloat(match[1].replace(',', '.')),
                    unit: match[2].toLowerCase() || undefined,
                    name: match[3].trim(),
                    originalText: line,
                };
            }

            return {
                name: line,
                originalText: line,
            };
        });
};

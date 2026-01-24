export interface Product {
    id: string;
    name: string;
    price: number;
    basePrice?: number; // per kg or per L
    unit: string;
}

export interface SupermarketBranch {
    id: string;
    chain: string;
    address: string;
    lat: number;
    lng: number;
    distance?: number;
    products: Product[];
}

export const SUPPORTED_CHAINS = ['REWE', 'EDEKA', 'ALDI Süd', 'LIDL', 'Kaufland'];

// Mock data generator for demonstration
export const getSupermarketData = (lat: number, lng: number, radiusKm: number): SupermarketBranch[] => {
    // In a real app, this would be an API call
    return [
        {
            id: '1',
            chain: 'REWE',
            address: 'Main St 1, 10115 Berlin',
            lat: lat + 0.005,
            lng: lng + 0.005,
            products: [
                { id: 'p1', name: 'Milk', price: 1.29, basePrice: 1.29, unit: 'L' },
                { id: 'p2', name: 'Eggs', price: 2.99, basePrice: 0.30, unit: 'piece' },
                { id: 'p3', name: 'Flour', price: 0.89, basePrice: 0.89, unit: 'kg' },
                { id: 'p4', name: 'Butter', price: 2.49, basePrice: 9.96, unit: 'kg' },
            ]
        },
        {
            id: '2',
            chain: 'ALDI Süd',
            address: 'Side Ave 12, 10115 Berlin',
            lat: lat - 0.003,
            lng: lng + 0.002,
            products: [
                { id: 'p1', name: 'Milk', price: 1.15, basePrice: 1.15, unit: 'L' },
                { id: 'p3', name: 'Flour', price: 0.79, basePrice: 0.79, unit: 'kg' },
                { id: 'p4', name: 'Butter', price: 2.35, basePrice: 9.40, unit: 'kg' },
            ]
        },
        {
            id: '3',
            chain: 'EDEKA',
            address: 'Luxury Blvd 5, 10115 Berlin',
            lat: lat + 0.01,
            lng: lng - 0.008,
            products: [
                { id: 'p1', name: 'Milk', price: 1.49, basePrice: 1.49, unit: 'L' },
                { id: 'p2', name: 'Eggs', price: 3.49, basePrice: 0.35, unit: 'piece' },
                { id: 'p3', name: 'Flour', price: 1.19, basePrice: 1.19, unit: 'kg' },
                { id: 'p4', name: 'Butter', price: 2.99, basePrice: 11.96, unit: 'kg' },
                { id: 'p5', name: 'Apples', price: 2.49, basePrice: 2.49, unit: 'kg' },
            ]
        }
    ].map(s => {
        // Very rough distance filter for demo
        const dist = Math.sqrt(Math.pow(s.lat - lat, 2) + Math.pow(s.lng - lng, 2)) * 111;
        return { ...s, distance: dist };
    }).filter(s => {
        const dist = s.distance as number;
        return dist <= radiusKm;
    });
};

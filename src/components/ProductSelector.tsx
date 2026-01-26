import { useState, useEffect } from 'react';
import type { Product } from '../api/types';
import * as api from '../api/client';

interface ProductSelectorProps {
    onSelectionChange: (selectedProductNames: string[]) => void;
}

export function ProductSelector({ onSelectionChange }: ProductSelectorProps) {
    const [products, setProducts] = useState<Product[]>([]);
    const [selectedProducts, setSelectedProducts] = useState<number[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        api.getProducts(100)
            .then((response) => {
                setProducts(response.products);
                setLoading(false);
            })
            .catch((error) => {
                console.error('Failed to load products:', error);
                setLoading(false);
            });
    }, []);

    useEffect(() => {
        // Notify parent of selection changes
        const selectedNames = selectedProducts
            .map(id => {
                const product = products.find(p => p.id === id);
                return product ? product.product_name : '';
            })
            .filter(name => name.length > 0);

        onSelectionChange(selectedNames);
    }, [selectedProducts, products, onSelectionChange]);

    const toggleProduct = (id: number) => {
        setSelectedProducts((prev) =>
            prev.includes(id)
                ? prev.filter((p) => p !== id)
                : [...prev, id]
        );
    };

    if (loading) {
        return (
            <div className="product-selector">
                <p className="form-hint">Loading available products...</p>
            </div>
        );
    }

    if (products.length === 0) {
        return (
            <div className="product-selector">
                <p className="form-hint">No products available. Please run the database setup.</p>
            </div>
        );
    }

    return (
        <div className="product-selector">
            <div className="product-selector-header">
                <span className="selection-count">
                    {selectedProducts.length} product{selectedProducts.length !== 1 ? 's' : ''} selected
                </span>
                {selectedProducts.length > 0 && (
                    <button
                        type="button"
                        className="btn-clear"
                        onClick={() => setSelectedProducts([])}
                    >
                        Clear All
                    </button>
                )}
            </div>
            <div className="product-list">
                {products.map((product) => (
                    <label key={product.id} className="product-item">
                        <input
                            type="checkbox"
                            checked={selectedProducts.includes(product.id)}
                            onChange={() => toggleProduct(product.id)}
                        />
                        <div className="product-info">
                            <span className="product-name">{product.product_name}</span>
                            <div className="product-meta">
                                {product.quantity && (
                                    <span className="product-quantity">{product.quantity}</span>
                                )}
                                {product.brands && (
                                    <span className="product-brand">{product.brands}</span>
                                )}
                            </div>
                        </div>
                    </label>
                ))}
            </div>
        </div>
    );
}

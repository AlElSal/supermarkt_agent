// Centralized API client - the ONLY place where fetch calls exist

import type {
    SupermarketListResponse,
    ProductListResponse,
    EvaluateRequest,
    EvaluateResponse,
} from './types';

const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

class APIError extends Error {
    status: number;

    constructor(status: number, message: string) {
        super(message);
        this.name = 'APIError';
        this.status = status;
    }
}

async function handleResponse<T>(response: Response): Promise<T> {
    if (!response.ok) {
        const errorText = await response.text();
        throw new APIError(
            response.status,
            `API Error ${response.status}: ${errorText}`
        );
    }
    return response.json();
}

export async function getSupermarkets(): Promise<SupermarketListResponse> {
    const response = await fetch(`${BASE_URL}/supermarkets`);
    return handleResponse<SupermarketListResponse>(response);
}

export async function getProducts(limit: number = 100): Promise<ProductListResponse> {
    const response = await fetch(`${BASE_URL}/products?limit=${limit}`);
    return handleResponse<ProductListResponse>(response);
}

export async function evaluate(
    request: EvaluateRequest
): Promise<EvaluateResponse> {
    const response = await fetch(`${BASE_URL}/evaluate`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(request),
    });
    return handleResponse<EvaluateResponse>(response);
}

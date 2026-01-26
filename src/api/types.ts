// TypeScript types aligned with OpenAPI schemas

export type SupermarketId =
    | "KAUFLAND"
    | "LIDL"
    | "ALDI_NORD"
    | "EDEKA"
    | "NETTO"
    | "PENNY"
    | "METRO";

export type CalculationMode = "EXACT_ONLY" | "EXACT_PLUS_ACCEPTED_SUBSTITUTES";

export type MatchType = "EXACT" | "SUBSTITUTED";

export type PriceType = "BASE_PRICE" | "PACKAGE_PRICE";

export interface Coordinates {
    lat: number;
    lon: number;
}

export interface PostalAddress {
    street: string;
    house_number?: string;
    postal_code: string;
    city: string;
    country?: string;
}

export interface LocationInput {
    address?: PostalAddress;
    coordinates?: Coordinates;
}

export interface AcceptedSubstitute {
    shopping_list_item: string;
    accepted_product_id: string;
}

export interface EvaluateRequest {
    shopping_list: string[];
    location: LocationInput;
    radius_km: number;
    enabled_supermarkets: SupermarketId[];
    mode: CalculationMode;
    accepted_substitutes?: AcceptedSubstitute[];
}

export interface SupermarketMeta {
    id: SupermarketId;
    display_name: string;
    is_default_enabled: boolean;
}

export interface SupermarketListResponse {
    supermarkets: SupermarketMeta[];
}

export interface Product {
    id: number;
    product_name: string;
    quantity?: string;
    brands?: string;
    categories?: string;
}

export interface ProductListResponse {
    products: Product[];
    total: number;
}

export interface RankedStoreRef {
    store_id: string;
    supermarket: SupermarketId;
    coverage_count: number;
    total_cost: number;
    currency: string;
}

export interface RankingResult {
    by_coverage_then_cost: RankedStoreRef[];
}

export interface StoreAddress {
    street: string;
    house_number?: string;
    postal_code: string;
    city: string;
    country: string;
}

export interface CoverageInfo {
    exact_count: number;
    substituted_count: number;
    total_count: number;
}

export interface CostInfo {
    total_cost: number;
    currency: string;
    note?: string;
}

export interface ProductMatch {
    product_id: string;
    product_name: string;
    quantity: number;
    unit: string;
    brand?: string;
}

export interface PriceUsed {
    amount: number;
    currency: string;
    price_type: PriceType;
    base_price_unit?: string;
}

export interface MatchedItem {
    shopping_list_item: string;
    match_type: MatchType;
    product: ProductMatch;
    price_used: PriceUsed;
}

export interface SubstituteCandidate {
    product_id: string;
    product_name: string;
    confidence: number;
    reason: string;
}

export interface SubstituteSuggestion {
    shopping_list_item: string;
    candidates: SubstituteCandidate[];
}

export interface StoreResult {
    store_id: string;
    supermarket: SupermarketId;
    store_name: string;
    address: StoreAddress;
    distance_km: number;
    coverage: CoverageInfo;
    costs: CostInfo;
    matches: MatchedItem[];
    missing_items: string[];
    substitute_suggestions: SubstituteSuggestion[];
}

export interface EvaluateRequestEcho {
    radius_km: number;
    enabled_supermarkets: SupermarketId[];
    mode: CalculationMode;
    resolved_location?: Coordinates;
}

export interface EvaluateResponse {
    request_echo: EvaluateRequestEcho;
    rankings: RankingResult;
    stores: StoreResult[];
}

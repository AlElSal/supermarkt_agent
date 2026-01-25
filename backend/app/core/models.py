from typing import List, Optional
from enum import Enum
from pydantic import BaseModel, Field

# Enums
class CalculationMode(str, Enum):
    EXACT_ONLY = "EXACT_ONLY"
    EXACT_PLUS_ACCEPTED_SUBSTITUTES = "EXACT_PLUS_ACCEPTED_SUBSTITUTES"

class SupermarketId(str, Enum):
    KAUFLAND = "KAUFLAND"
    LIDL = "LIDL"
    ALDI_NORD = "ALDI_NORD"
    EDEKA = "EDEKA"
    NETTO = "NETTO"
    # Keeping these for compatibility with current data if needed, or strictly following prompt
    # The prompt lists KAUFLAND, EDEKA, ALDI, LIDL, NETTO. 
    # ALDI usually means ALDI Nord or Süd depending on region in Germany, prompt says "Aldi". 
    # API contract says ALDI_NORD. I will stick to API contract.
    PENNY = "PENNY"
    METRO = "METRO"

class MatchType(str, Enum):
    EXACT = "EXACT"
    SUBSTITUTED = "SUBSTITUTED"

class PriceType(str, Enum):
    BASE_PRICE = "BASE_PRICE"
    PACKAGE_PRICE = "PACKAGE_PRICE"

# Shared Components
class PostalAddress(BaseModel):
    street: str
    house_number: Optional[str] = None
    postal_code: str
    city: str
    country: str = "DE"


class Coordinates(BaseModel):
    lat: float
    lon: float

class AcceptedSubstitute(BaseModel):
    shopping_list_item: str
    accepted_product_id: str

class LocationInput(BaseModel):
    # Pydantic handles OneOf via Unions roughly, but for simplicity in FastAPI:
    address: Optional[PostalAddress] = None
    coordinates: Optional[Coordinates] = None

class ParsedItem(BaseModel):
    name: str
    quantity: Optional[float] = None
    unit: Optional[str] = None
    original_text: str

class EvaluateRequest(BaseModel):
    shopping_list: List[str]
    location: LocationInput
    radius_km: float = Field(..., ge=0.1)
    enabled_supermarkets: List[SupermarketId]
    mode: CalculationMode = CalculationMode.EXACT_ONLY
    accepted_substitutes: Optional[List[AcceptedSubstitute]] = None

class SupermarketMeta(BaseModel):
    id: SupermarketId
    display_name: str
    is_default_enabled: bool

class SupermarketListResponse(BaseModel):
    supermarkets: List[SupermarketMeta]

# Response Components
class RankedStoreRef(BaseModel):
    store_id: str
    supermarket: SupermarketId
    coverage_count: int
    total_cost: float
    currency: str = "EUR"

class RankingResult(BaseModel):
    by_coverage_then_cost: List[RankedStoreRef]

class StoreAddress(BaseModel):
    street: str
    house_number: str = ""
    postal_code: str
    city: str
    country: str = "DE"

class CoverageInfo(BaseModel):
    exact_count: int
    substituted_count: int
    total_count: int

class CostInfo(BaseModel):
    total_cost: float
    currency: str = "EUR"
    note: Optional[str] = None

class ProductMatch(BaseModel):
    product_id: str
    product_name: str
    quantity: float
    unit: str
    brand: Optional[str] = None

class PriceUsed(BaseModel):
    amount: float
    currency: str
    price_type: PriceType
    base_price_unit: Optional[str] = None

class MatchedItem(BaseModel):
    shopping_list_item: str
    match_type: MatchType
    product: ProductMatch
    price_used: PriceUsed

class SubstituteCandidate(BaseModel):
    product_id: str
    product_name: str
    confidence: float
    reason: str

class SubstituteSuggestion(BaseModel):
    shopping_list_item: str
    candidates: List[SubstituteCandidate]

class StoreResult(BaseModel):
    store_id: str
    supermarket: SupermarketId
    store_name: str
    address: StoreAddress
    distance_km: float
    coverage: CoverageInfo
    costs: CostInfo
    matches: List[MatchedItem]
    missing_items: List[str]
    substitute_suggestions: List[SubstituteSuggestion]

class EvaluateRequestEcho(BaseModel):
    radius_km: float
    enabled_supermarkets: List[SupermarketId]
    mode: CalculationMode
    resolved_location: Optional[Coordinates]

class EvaluateResponse(BaseModel):
    request_echo: EvaluateRequestEcho
    rankings: RankingResult
    stores: List[StoreResult]

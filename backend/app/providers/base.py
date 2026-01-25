from typing import List, Protocol
from app.core.models import SupermarketId

# Define minimal structures for internal provider data
class ProviderProduct:
    def __init__(self, id: str, name: str, price: float, unit: str, base_price: float = None):
        self.id = id
        self.name = name
        self.price = price
        self.unit = unit
        self.base_price = base_price if base_price is not None else price

class StoreBranch:
    def __init__(self, id: str, chain: SupermarketId, name: str, lat: float, lng: float, products: List[ProviderProduct]):
        self.id = id
        self.chain = chain
        self.name = name
        self.address = None  # Will be set by provider
        self.lat = lat
        self.lng = lng
        self.products = products


class SupermarketProvider(Protocol):
    def get_branches(self, lat: float, lng: float, radius_km: float) -> List[StoreBranch]:
        ...

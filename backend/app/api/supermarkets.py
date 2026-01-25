from fastapi import APIRouter
from app.core.models import SupermarketListResponse, SupermarketMeta, SupermarketId

router = APIRouter()

@router.get("/supermarkets", response_model=SupermarketListResponse)
def list_supermarkets():
    return SupermarketListResponse(supermarkets=[
        SupermarketMeta(id=SupermarketId.KAUFLAND, display_name="Kaufland", is_default_enabled=True),
        SupermarketMeta(id=SupermarketId.EDEKA, display_name="EDEKA", is_default_enabled=True),
        SupermarketMeta(id=SupermarketId.ALDI_NORD, display_name="ALDI Nord", is_default_enabled=True),
        SupermarketMeta(id=SupermarketId.LIDL, display_name="Lidl", is_default_enabled=True),
        SupermarketMeta(id=SupermarketId.NETTO, display_name="Netto", is_default_enabled=True),
    ])

"""API endpoint for fetching available products."""

from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
import sqlite3
from pathlib import Path

router = APIRouter()


class Product(BaseModel):
    """Product model."""
    id: int
    product_name: str
    quantity: str | None = None
    brands: str | None = None
    categories: str | None = None


class ProductListResponse(BaseModel):
    """Response model for product list."""
    products: List[Product]
    total: int


def get_db_path() -> str:
    """Get the path to the SQLite database."""
    # Try to find the database in the data folder
    data_dir = Path(__file__).parent.parent.parent.parent / "data"
    db_path = data_dir / "example_grocery.db"
    
    if db_path.exists():
        return str(db_path)
    
    # Fallback to a default path
    return str(data_dir / "grocery.db")


@router.get("/products", response_model=ProductListResponse)
def get_products(limit: int = 100):
    """Get available products from the database.
    
    Args:
        limit: Maximum number of products to return (default: 100)
    
    Returns:
        ProductListResponse with list of products
    """
    db_path = get_db_path()
    
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get products
        cursor.execute("""
            SELECT id, product_name, quantity, brands, categories
            FROM product
            WHERE product_name IS NOT NULL
            ORDER BY product_name
            LIMIT ?
        """, (limit,))
        
        products = []
        for row in cursor.fetchall():
            products.append(Product(
                id=row['id'],
                product_name=row['product_name'],
                quantity=row['quantity'],
                brands=row['brands'],
                categories=row['categories']
            ))
        
        # Get total count
        cursor.execute("SELECT COUNT(*) as total FROM product WHERE product_name IS NOT NULL")
        total = cursor.fetchone()['total']
        
        conn.close()
        
        return ProductListResponse(products=products, total=total)
        
    except Exception as e:
        # If database doesn't exist or error, return empty list
        return ProductListResponse(products=[], total=0)

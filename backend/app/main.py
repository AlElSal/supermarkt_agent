from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import evaluate, supermarkets, products
from app.settings import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="API to evaluate daily supermarket offers against a personal shopping list."
)

# CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(supermarkets.router, tags=["supermarkets"])
app.include_router(products.router, tags=["products"])
app.include_router(evaluate.router, tags=["evaluate"])

@app.get("/")
def root():
    return {"message": "Grocery Decision Agent API", "version": settings.app_version}

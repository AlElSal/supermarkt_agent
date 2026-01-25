# Architecture Diagram

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │              React Frontend (Vite)                      │    │
│  │                                                          │    │
│  │  - Minimal UI (no business logic)                       │    │
│  │  - Form inputs (shopping list, location, radius)        │    │
│  │  - Results display                                      │    │
│  │  - Fetches data from backend API                        │    │
│  └────────────────────────────────────────────────────────┘    │
│                            │                                     │
└────────────────────────────┼─────────────────────────────────────┘
                             │ HTTP/JSON
                             │
┌────────────────────────────▼─────────────────────────────────────┐
│                    FastAPI Backend (Python)                      │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                    app/main.py                          │    │
│  │  - FastAPI app initialization                           │    │
│  │  - CORS middleware                                      │    │
│  │  - Router registration                                  │    │
│  └────────────────────────────────────────────────────────┘    │
│                            │                                     │
│         ┌──────────────────┴──────────────────┐                │
│         │                                      │                │
│  ┌──────▼──────┐                      ┌───────▼──────┐         │
│  │   app/api/  │                      │  app/api/    │         │
│  │ evaluate.py │                      │supermarkets.py│        │
│  │             │                      │              │         │
│  │POST /evaluate│                     │GET /supermarkets│      │
│  └──────┬──────┘                      └──────────────┘         │
│         │                                                       │
│         │ Uses                                                  │
│         │                                                       │
│  ┌──────▼──────────────────────────────────────────────┐      │
│  │              app/core/ (Business Logic)              │      │
│  │                                                       │      │
│  │  ┌─────────────┐  ┌──────────┐  ┌────────────┐     │      │
│  │  │  models.py  │  │parser.py │  │ engine.py  │     │      │
│  │  │             │  │          │  │            │     │      │
│  │  │ Pydantic    │  │Shopping  │  │Comparison  │     │      │
│  │  │ Models      │  │List      │  │Engine      │     │      │
│  │  │ (API        │  │Parser    │  │(Coverage & │     │      │
│  │  │ Contract)   │  │          │  │ Cost)      │     │      │
│  │  └─────────────┘  └──────────┘  └────────────┘     │      │
│  └──────────────────────────┬────────────────────────┘       │
│                             │                                  │
│                             │ Uses                             │
│                             │                                  │
│  ┌──────────────────────────▼────────────────────────┐        │
│  │           app/providers/ (Data Layer)              │        │
│  │                                                     │        │
│  │  ┌──────────┐           ┌──────────┐              │        │
│  │  │ base.py  │           │ demo.py  │              │        │
│  │  │          │           │          │              │        │
│  │  │Provider  │◄──────────│Demo      │              │        │
│  │  │Interface │implements │Provider  │              │        │
│  │  │          │           │(Mock     │              │        │
│  │  │          │           │ Data)    │              │        │
│  │  └──────────┘           └──────────┘              │        │
│  └─────────────────────────────────────────────────┘         │
│                                                                │
│  ┌─────────────────────────────────────────────────────┐     │
│  │              app/db/ (Persistence)                   │     │
│  │                                                       │     │
│  │  [Planned: SQLite for evaluation run storage]        │     │
│  └─────────────────────────────────────────────────────┘     │
│                                                                │
│  ┌─────────────────────────────────────────────────────┐     │
│  │            app/settings.py (Config)                  │     │
│  │                                                       │     │
│  │  - App name, version                                 │     │
│  │  - Database URL                                      │     │
│  │  - Environment variables                             │     │
│  └─────────────────────────────────────────────────────┘     │
└──────────────────────────────────────────────────────────────┘
```

## Data Flow

### Evaluate Request Flow

```
1. User submits form in React UI
   ↓
2. Frontend sends POST /evaluate with:
   - shopping_list: ["500g Flour", "2 Milk", ...]
   - location: {coordinates: {lat, lon}}
   - radius_km: 5.0
   - enabled_supermarkets: ["KAUFLAND", "LIDL", ...]
   ↓
3. API route (app/api/evaluate.py):
   - Receives request
   - Validates with Pydantic models
   ↓
4. Parser (app/core/parser.py):
   - Parses shopping list strings
   - Extracts quantities and units
   - Returns ParsedItem objects
   ↓
5. Provider (app/providers/demo.py):
   - Retrieves store branches within radius
   - Returns mock product data
   ↓
6. Engine (app/core/engine.py):
   - Matches shopping items to products
   - Calculates coverage and costs
   - Ranks stores by coverage (desc) then cost (asc)
   ↓
7. API route constructs response:
   - Rankings summary
   - Detailed store results
   - Matched items with prices
   ↓
8. Frontend displays results:
   - Top recommendation
   - Coverage and cost breakdown
   - Product matches
```

## Module Dependencies

```
app/main.py
  ├── app/settings.py
  ├── app/api/evaluate.py
  │     ├── app/core/models.py
  │     ├── app/core/parser.py
  │     ├── app/core/engine.py
  │     └── app/providers/demo.py
  │           └── app/providers/base.py
  └── app/api/supermarkets.py
        └── app/core/models.py
```

## Design Principles

1. **Separation of Concerns**
   - API layer handles HTTP
   - Core layer contains business logic
   - Providers abstract data sources

2. **Provider Pattern**
   - `SupermarketProvider` interface
   - Easy to swap demo data for real APIs
   - Testable in isolation

3. **API Contract First**
   - Pydantic models match OpenAPI spec
   - Type safety throughout
   - Automatic validation

4. **Minimal Frontend**
   - No business logic in React
   - Pure UI component
   - Backend does all processing

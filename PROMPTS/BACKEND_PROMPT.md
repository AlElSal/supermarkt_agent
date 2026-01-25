# Backend Implementation (FastAPI)

## Purpose

Implement a minimal, reproducible backend that evaluates a shopping list against supermarket offers and returns a ranked single-store recommendation.

The backend must strictly follow the OpenAPI contract defined in `API_CONTRACT_PROMPT.md`.

---

## Technology Stack

- Python 3.x
- FastAPI (API layer and OpenAPI generation)
- Pydantic (request/response models)
- SQLite (default persistence)
- pytest (tests)

No additional frameworks unless explicitly required.

---

## High-Level Responsibilities

The backend is responsible for:

- exposing REST endpoints defined in the OpenAPI contract,
- performing all evaluation logic (matching, pricing, ranking),
- isolating data sources via a provider interface,
- persisting evaluation runs for reproducibility,
- returning transparent and explainable results.

---

## Required Project Structure

```
backend/
  app/
    main.py                  # FastAPI app initialization
    api/
      routes.py              # API endpoints (/supermarkets, /evaluate)
      schemas.py             # Pydantic models (OpenAPI-aligned)
    core/
      engine.py              # Orchestrates the evaluation flow
      matching.py            # Exact matching + substitute suggestions
      pricing.py             # Price selection logic (base vs package)
      scoring.py             # Coverage-first, then cost ranking
      distance.py            # Geodesic distance and radius filtering
    providers/
      base.py                # Provider interface
      demo_provider.py       # Deterministic demo data source
    db/
      session.py             # SQLite setup
      models.py              # DB models (evaluation runs)
      repository.py          # Save/load evaluation runs
    settings.py              # Configuration (env vars)
  tests/
    test_engine.py
    test_api.py
```

---

## Provider Concept (Mandatory)

All supermarket data must be accessed via a **provider interface**.

Each provider must supply:
- store branches:
  - store_id
  - supermarket chain
  - store name
  - address
  - coordinates (lat, lon)
- daily offers per store:
  - product_id
  - product_name
  - quantity
  - unit
  - price
  - optional base_price (€/kg or €/L)

### DemoProvider

- A `DemoProvider` must exist.
- It must return deterministic, hard-coded data.
- All tests must rely on the DemoProvider only.
- Real supermarket providers are optional and not required.

---

## Core Evaluation Logic

### Inputs

- shopping list (array of strings)
- location (postal address or coordinates)
- radius_km
- enabled supermarkets
- calculation mode:
  - EXACT_ONLY (default)
  - EXACT_PLUS_ACCEPTED_SUBSTITUTES
- accepted substitutes (optional)

---

### Evaluation Steps

1. Resolve location:
   - Use coordinates directly if provided.
   - If postal address is provided, geocode it.
   - If geocoding fails, return a 400 error.

2. Filter store branches:
   - Only enabled supermarkets.
   - Only stores within radius_km.

3. For each store:
   - Fetch daily offers.
   - Match shopping list items exactly.
   - Identify missing items.
   - Generate substitute suggestions for missing items (non-scoring).

4. Pricing:
   - If a base price exists (€/kg or €/L), use it.
   - Otherwise, use the package price.
   - Record price type explicitly.

5. Substitute handling:
   - In EXACT_ONLY mode: substitutes do not affect results.
   - In EXACT_PLUS_ACCEPTED_SUBSTITUTES mode:
     - include only user-accepted substitutes,
     - mark them as SUBSTITUTED matches.

6. Compute per-store results:
   - coverage:
     - exact_count
     - substituted_count
     - total_count
   - total cost:
     - sum of all used prices
   - matched items:
     - product name
     - quantity and unit
     - price used and price type
   - missing items
   - substitute suggestions

---

## Ranking Rules

Stores must be ranked by:
1. total_count (coverage)
2. total_cost (ascending)
3. distance_km (ascending, tie-breaker)

Ranking must be included in the response as references to store results.

---

## Persistence (SQLite)

Persist evaluation runs for reproducibility.

Minimum data to store:
- timestamp
- request payload (JSON)
- response payload (JSON)

The database is not used for analytics or optimization.

---

## API Endpoints

### GET /supermarkets

- Return all supported supermarket chains.
- Include:
  - id
  - display_name
  - is_default_enabled

---

### POST /evaluate

- Validate request against schemas.
- Run evaluation engine.
- Return response exactly matching the OpenAPI schema.

Return HTTP 400 for:
- missing location
- invalid radius
- address resolution failure

---

## Substitute Suggestions (Rules)

- Generated only for missing items.
- Never included in calculations unless explicitly accepted by the user.
- Each suggestion includes:
  - product name
  - confidence score (0–1)
  - short explanation

No advanced ML is required.

---

## Tests (Minimal but Sufficient)

### Engine Tests

- Base price is preferred over package price.
- Exact matches are counted correctly.
- Accepted substitutes are included only in the correct mode.

### API Tests

- POST /evaluate returns 200 for valid input.
- Response contains:
  - rankings
  - store results
  - matched items with name, quantity, unit, and price.

Tests must run with the DemoProvider.

---

## Non-Goals

- No price prediction
- No multi-store shopping
- No route optimization
- No coupons or loyalty programs

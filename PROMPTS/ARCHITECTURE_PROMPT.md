# Technologies and System Architecture

## Technology Stack (Minimal, Reproducible)

### Backend
- **Python + FastAPI**
  - Provides the REST API for evaluation requests
  - Generates OpenAPI specs automatically
- **Core evaluation module (pure Python)**
  - Contains matching, scoring, pricing, and distance logic
  - Independent from web frameworks for easy testing

### Database
- **SQLite** (default)
  - Persists evaluation runs and user-accepted substitutes
  - Optional: caching of daily offers (provider-dependent)

### Frontend
- **Web frontend** (minimal UI)
  - Collects shopping list + location + radius + enabled supermarkets
  - Displays ranked results and matched item details (product name, quantity/unit, price used)

### Containerization / Runtime
- **Docker + docker-compose**
  - Runs backend (and optionally frontend) consistently across machines

### Testing
- **pytest** for backend and core logic
- Frontend tests are minimal and focus on core rendering and API integration

---

## System Architecture (High-Level)

The system is split into four layers:

1. **Frontend (UI Layer)**
   - Sends evaluation requests to the backend via a centralized API client
   - Renders results (rankings + store details + matched items)

2. **API Layer (FastAPI)**
   - Validates input (shopping list, location, radius, enabled supermarkets, accepted substitutes)
   - Calls the core evaluation engine
   - Returns results strictly following the OpenAPI contract

3. **Core Evaluation Engine (Domain Layer)**
   Responsible for the actual decision logic:
   - Normalizes shopping list items
   - Matches items against store offers
   - Computes distance-based filtering (radius)
   - Computes coverage-first ranking, then cost ranking
   - Applies pricing rules:
     - Prefer base prices (€/kg, €/L) when available
     - Fall back to package prices otherwise
   - Supports two calculation modes:
     1) **Exact Only** (default)
     2) **Exact + Accepted Substitutes** (only after user acceptance)

4. **Provider Layer (Data Sources)**
   - Uses a provider interface to retrieve:
     - store branches (with coordinates and address)
     - daily offers (product name, quantity/unit, price and/or base price)
   - At least one **DemoProvider** must exist to guarantee reproducibility.
   - Additional providers can be added without changing core logic.

---

## Data Flow (Request → Result)

1. User enters shopping list + location + radius + selected supermarkets in the frontend.
2. Frontend sends `POST /evaluate` to the backend.
3. Backend:
   - resolves/validates location (address or coordinates),
   - filters store branches by radius (km),
   - retrieves offers via providers,
   - runs the core evaluation engine.
4. Backend returns:
   - ranked supermarkets (coverage first, then cost),
   - per-store details:
     - store address + distance,
     - matched items including **product name, quantity/unit, and price used**,
     - missing items,
     - substitute suggestions,
     - accepted substitutes (if provided).
5. Frontend renders results.

---

## Key Design Decisions (Why This Architecture)

- **Provider interface** isolates unstable external data sources from the evaluation logic.
- **Core engine is framework-independent**, making testing easy and preventing overengineering.
- **OpenAPI is the contract** between frontend and backend, reducing drift.
- **DemoProvider guarantees reproducibility**, even if real supermarket sites change.
- Substitute handling remains controlled:
  - suggestions are shown,
  - only user-accepted substitutes affect calculations.

---

## Non-Goals (Architectural)

- No route optimization or multi-store splitting
- No price prediction
- No automated coupon/loyalty integration
- No autonomous substitute replacement without user approval

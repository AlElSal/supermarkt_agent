# Frontend Implementation (Minimal, Structured)

## Goal

Build a minimal but well-structured frontend that:
- collects user input (shopping list, location, radius, enabled supermarkets),
- calls the backend via a **centralized API client**,
- displays results clearly (ranking + per-store details),
- supports substitute acceptance and re-evaluation.

This frontend is built to score **2 points** (functional + well-structured with centralized backend communication).  
Tests are optional; add only minimal tests if needed later.

---

## Technology Stack

Pick ONE and keep it minimal:
- **Option A (recommended):** Vite + React + TypeScript
- Option B: Plain HTML/JS (only if you strongly prefer no framework)

Assume Option A unless explicitly changed.

---

## Required Folder Structure

frontend/
src/
main.tsx
App.tsx
api/
client.ts         # the ONLY place where fetch calls exist
types.ts          # TypeScript types aligned to OpenAPI schemas
components/
InputForm.tsx
ResultsView.tsx
StoreCard.tsx
package.json
vite.config.ts
README.md

Rules:
- All backend calls must go through `src/api/client.ts`.
- UI components must not call `fetch` directly.

---

## UI Requirements (Minimal)

### Input Form
Fields:
1. Shopping list (multiline textarea; one item per line)
2. Location input:
   - Address fields: street, house number, postal code, city
   - Optional fallback: lat, lon (only if user wants)
3. Radius (km)
4. Supermarket toggles (checkbox list from `GET /supermarkets`)
5. Calculation mode selector:
   - EXACT_ONLY (default)
   - EXACT_PLUS_ACCEPTED_SUBSTITUTES (enabled only after user accepts substitutes)

Actions:
- Button: **Evaluate**

---

## Result Display Requirements

### Ranking Table (Top-Level)
Show a ranked list of stores (single-store options), ordered by:
- coverage first
- then total cost
- then distance

Columns:
- Rank
- Supermarket
- Store name
- Distance (km)
- Coverage (exact + substituted + total)
- Total cost (EUR)

---

### Per-Store Detail View
For each store (branch), show:

1. Store metadata:
   - supermarket name
   - store name
   - full address
   - distance_km

2. Matched items table:
   - shopping_list_item
   - match_type (EXACT or SUBSTITUTED)
   - product_name
   - quantity + unit
   - price_used (amount + currency)
   - price_type (BASE_PRICE or PACKAGE_PRICE)

3. Missing items list

4. Substitute suggestions section:
   - For each missing item, show suggested candidates:
     - product_name
     - confidence
     - reason
     - button: **Accept**
   - Accepted substitutes are collected client-side and sent back on re-evaluation.

---

## Substitute Acceptance Flow (Required)

- In default mode (EXACT_ONLY):
  - Show substitute suggestions.
  - Do NOT include them in totals or rankings.

- When user clicks **Accept** on a suggestion:
  - Add to `accepted_substitutes[]` list in frontend state.
  - Allow user to switch mode to `EXACT_PLUS_ACCEPTED_SUBSTITUTES`.
  - Re-run evaluation by calling `POST /evaluate` with:
    - `mode = EXACT_PLUS_ACCEPTED_SUBSTITUTES`
    - `accepted_substitutes` included

The UI must clearly indicate that substitutes affect results only after acceptance.

---

## API Client Requirements (Centralized)

### `src/api/client.ts`
Must expose:
- `getSupermarkets(): Promise<SupermarketListResponse>`
- `evaluate(req: EvaluateRequest): Promise<EvaluateResponse>`

Rules:
- One base URL (env var or constant)
- Handle errors:
  - if backend returns 400, show message in UI

### `src/api/types.ts`
Define types aligned with the OpenAPI schemas:
- EvaluateRequest / EvaluateResponse
- StoreResult, MatchedItem, etc.

Keep typing minimal but correct.

---

## State Management (Keep It Simple)

Use React local state in `App.tsx`:
- `supermarkets`
- `formState`
- `evaluationResult`
- `acceptedSubstitutes`

No Redux, no Zustand, no overengineering.

---

## Non-Goals

- No authentication
- No fancy UI / design system requirement
- No caching on frontend
- No route optimization
- No multi-store shopping

---

## Minimal Run Instructions (for README)

- Install: `npm install`
- Run: `npm run dev`
- Backend must be running at the configured base URL (e.g. `http://localhost:8000`)

---

## Optional Minimal Frontend Tests (Only if Needed)

If adding tests for extra points:
- Use Vitest
- One test:
  - verify `ResultsView` renders ranking rows given a mocked response
  - verify API client is called through `client.ts` only

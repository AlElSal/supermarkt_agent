# Frontend Refactoring Summary

## Overview

Successfully refactored the frontend to strictly adhere to the guidelines specified in `PROMPTS/FRONTEND_PROMPT.md`.

## Changes Made

### 1. New Frontend Structure

Created the required frontend architecture:
```
src/
├── main.tsx                 # Entry point (unchanged)
├── App.tsx                  # NEW: Centralized state management
├── index.css                # UPDATED: Minimal, clean styles
├── api/                     # NEW: Centralized API layer
│   ├── client.ts            # API client (ONLY place with fetch)
│   └── types.ts             # TypeScript types (OpenAPI aligned)
└── components/              # NEW: UI components
    ├── InputForm.tsx        # Shopping list input form
    ├── ResultsView.tsx      # Results display
    └── StoreCard.tsx        # Individual store details
```

### 2. Centralized API Client (`src/api/client.ts`)

**Key Features:**
- ✅ Single source of truth for all backend communication
- ✅ Base URL configuration via environment variable
- ✅ Error handling with custom `APIError` class
- ✅ Two functions exposed:
  - `getSupermarkets()`: Fetches available supermarket chains
  - `evaluate(request)`: Evaluates shopping list

**Rules Enforced:**
- NO `fetch` calls anywhere else in the codebase
- All components use the API client exclusively

### 3. TypeScript Types (`src/api/types.ts`)

**Complete type definitions aligned with OpenAPI spec:**
- Request types: `EvaluateRequest`, `LocationInput`, `AcceptedSubstitute`
- Response types: `EvaluateResponse`, `SupermarketListResponse`
- Data types: `StoreResult`, `MatchedItem`, `SubstituteSuggestion`
- Enums: `SupermarketId`, `CalculationMode`, `MatchType`, `PriceType`

All types match the backend Pydantic models exactly.

### 4. Component Architecture

#### `InputForm.tsx`
**Responsibilities:**
- Collect user input (shopping list, location, radius, supermarkets)
- Fetch available supermarkets on mount
- Manage form state locally
- Emit form data to parent on submit
- Disable substitute mode until substitutes are accepted

**Fields:**
- Shopping list (multiline textarea)
- Location (address OR coordinates)
- Radius (km)
- Supermarket toggles (checkboxes)
- Calculation mode selector

#### `ResultsView.tsx`
**Responsibilities:**
- Display ranking table (top-level summary)
- Render detailed store cards
- Pass substitute acceptance handler to cards

**Features:**
- Ranking table with columns: Rank, Supermarket, Store, Distance, Coverage, Cost
- Detailed store cards for each result
- Clean, tabular layout

#### `StoreCard.tsx`
**Responsibilities:**
- Display individual store details
- Show matched items table
- List missing items
- Display substitute suggestions with "Accept" buttons

**Sections:**
1. Store metadata (name, address, distance)
2. Coverage and cost stats
3. Matched items table (with match type, product, price)
4. Missing items list
5. Substitute suggestions (with confidence, reason, accept button)

### 5. State Management (`App.tsx`)

**Simple React state (no Redux/Zustand):**
- `evaluationResult`: Current evaluation response
- `acceptedSubstitutes`: List of user-accepted substitutes
- `loading`: Loading state
- `error`: Error message

**Flow:**
1. User fills form → `handleEvaluate` called
2. Build `EvaluateRequest` from form data
3. Call `api.evaluate(request)`
4. Display results in `ResultsView`
5. User accepts substitute → add to `acceptedSubstitutes`
6. User switches mode and re-evaluates with substitutes

### 6. Substitute Acceptance Flow

**Implementation:**
- In `EXACT_ONLY` mode: Show suggestions but don't include in totals
- User clicks "Accept" → Add to `acceptedSubstitutes` state
- Alert user to switch mode
- Enable `EXACT_PLUS_ACCEPTED_SUBSTITUTES` mode
- Re-evaluation includes `accepted_substitutes` in request
- Backend recalculates with substitutes

### 7. Styling (`index.css`)

**Minimal, clean design:**
- No glassmorphism or fancy effects
- Simple color scheme (blue primary, gray neutrals)
- Responsive tables and cards
- Clear visual hierarchy
- Mobile-friendly responsive design

**Key styles:**
- Form inputs with focus states
- Ranking table with hover effects
- Store cards with sections
- Match type badges (EXACT = green, SUBSTITUTED = yellow)
- Missing items with red accent
- Substitute candidates with accept buttons

## Deleted Files

None - this was a clean refactor with new files added.

## Compliance with Guidelines

### ✅ FRONTEND_PROMPT.md Requirements

**Technology Stack:**
- ✅ Vite + React + TypeScript

**Folder Structure:**
- ✅ `src/api/client.ts` - Centralized API client
- ✅ `src/api/types.ts` - TypeScript types
- ✅ `src/components/` - UI components
- ✅ All fetch calls ONLY in `client.ts`

**UI Requirements:**
- ✅ Input form with all required fields
- ✅ Ranking table with coverage/cost/distance
- ✅ Per-store detail view
- ✅ Matched items table
- ✅ Missing items list
- ✅ Substitute suggestions with accept flow

**API Client:**
- ✅ Centralized in `client.ts`
- ✅ Error handling
- ✅ Base URL configuration
- ✅ Two functions: `getSupermarkets()`, `evaluate()`

**State Management:**
- ✅ Simple React state in `App.tsx`
- ✅ No Redux/Zustand
- ✅ Local component state where appropriate

**Substitute Flow:**
- ✅ Show suggestions in EXACT_ONLY mode
- ✅ Accept button adds to state
- ✅ Enable mode switch after acceptance
- ✅ Re-evaluation with accepted substitutes

## Testing

### Manual Testing Checklist

- [ ] Form loads with default values
- [ ] Supermarkets fetched and displayed
- [ ] Evaluation request sent correctly
- [ ] Results displayed in ranking table
- [ ] Store cards show all details
- [ ] Matched items table populated
- [ ] Missing items listed
- [ ] Substitute suggestions shown
- [ ] Accept button works
- [ ] Mode switch enabled after acceptance
- [ ] Re-evaluation includes substitutes

## API Integration

**Endpoints Used:**
- `GET /supermarkets` - Fetched on component mount
- `POST /evaluate` - Called on form submit

**Request Example:**
```json
{
  "shopping_list": ["500g Flour", "2 Milk", "Eggs"],
  "location": {
    "coordinates": {"lat": 52.5200, "lon": 13.4050}
  },
  "radius_km": 5.0,
  "enabled_supermarkets": ["KAUFLAND", "LIDL", "EDEKA"],
  "mode": "EXACT_ONLY",
  "accepted_substitutes": []
}
```

## Running the Frontend

```bash
# Install dependencies (if needed)
npm install

# Start development server
npm run dev
```

Frontend runs on: `http://localhost:5173`
Backend must be running on: `http://localhost:8000`

## Environment Variables

Optional `.env` file:
```
VITE_API_BASE_URL=http://localhost:8000
```

## Next Steps (Optional)

From `FRONTEND_PROMPT.md`:

### Optional Tests (Vitest)
- [ ] Test `ResultsView` renders ranking rows
- [ ] Verify API client is called through `client.ts` only
- [ ] Mock API responses for component tests

## Summary

**Status**: ✅ COMPLETE

The frontend has been successfully refactored to:
- ✅ Use centralized API client (no direct fetch in components)
- ✅ Follow required folder structure
- ✅ Implement all UI requirements
- ✅ Support substitute acceptance flow
- ✅ Use minimal, clean styling
- ✅ Maintain simple state management
- ✅ Align types with OpenAPI spec

**Ready for**: Manual testing and optional test suite implementation

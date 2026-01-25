# Supermarkt Agent

A decision support system for grocery shopping that compares supermarket offerings against a personal shopping list within a configurable geographic radius.

## Architecture

This project follows a **Python/FastAPI backend** with a **minimal React frontend** architecture:

- **Backend**: Python 3.x + FastAPI (REST API)
- **Frontend**: React + Vite (Thin client UI)
- **Data**: SQLite (planned for persistence)
- **Testing**: pytest

## Project Structure

```
supermarkt_agent/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── settings.py          # Configuration management
│   │   ├── api/                 # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── evaluate.py      # POST /evaluate endpoint
│   │   │   └── supermarkets.py  # GET /supermarkets endpoint
│   │   ├── core/                # Core business logic
│   │   │   ├── __init__.py
│   │   │   ├── models.py        # Pydantic models (API contract)
│   │   │   ├── parser.py        # Shopping list parser
│   │   │   └── engine.py        # Comparison engine
│   │   ├── providers/           # Data providers
│   │   │   ├── __init__.py
│   │   │   ├── base.py          # Provider interfaces
│   │   │   └── demo.py          # Demo/mock provider
│   │   └── db/                  # Database (planned)
│   │       └── __init__.py
│   └── requirements.txt
├── src/                         # Frontend React app
│   ├── main.tsx
│   ├── App.tsx                  # Main application component
│   ├── index.css                # Minimal styles
│   ├── api/                     # Centralized API layer
│   │   ├── client.ts            # API client (only place with fetch)
│   │   └── types.ts             # TypeScript types (OpenAPI aligned)
│   └── components/              # UI components
│       ├── InputForm.tsx        # Shopping list input form
│       ├── ResultsView.tsx      # Results display
│       └── StoreCard.tsx        # Individual store details
├── scripts/                     # Utility scripts
│   └── verify_refactored_backend.py
├── PROMPTS/                     # Project documentation
│   ├── PROBLEM_PROMPT.md
│   ├── ARCHITECTURE_PROMPT.md
│   ├── API_CONTRACT_PROMPT.md
│   ├── BACKEND_PROMPT.md
│   ├── FRONTEND_PROMPT.md
│   └── AI_DEV_PROMPT.md
└── AGENTS.md                    # Project guidelines & rules
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- `uv` (Python package manager)

### Backend Setup

1. Install dependencies:
```bash
cd backend
uv pip install -r requirements.txt
```

2. Start the backend server:
```bash
uv run uvicorn app.main:app --port 8000
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm run dev
```

The UI will be available at `http://localhost:5173`

## API Endpoints

### `GET /supermarkets`
Returns list of supported supermarket chains.

### `POST /evaluate`
Evaluates a shopping list against available supermarkets.

**Request:**
```json
{
  "shopping_list": ["500g Flour", "2 Milk", "Eggs"],
  "location": {
    "coordinates": {"lat": 52.5200, "lon": 13.4050}
  },
  "radius_km": 5.0,
  "enabled_supermarkets": ["KAUFLAND", "LIDL", "EDEKA"],
  "mode": "EXACT_ONLY"
}
```

**Response:**
```json
{
  "request_echo": {...},
  "rankings": {
    "by_coverage_then_cost": [...]
  },
  "stores": [...]
}
```

See `PROMPTS/API_CONTRACT_PROMPT.md` for the complete OpenAPI specification.

## Development

### Running Tests

Backend verification:
```bash
python scripts/verify_refactored_backend.py
```

### Code Organization

- **API Contract First**: All models are defined in `app/core/models.py` following the OpenAPI spec
- **Provider Pattern**: Data sources are abstracted via the `SupermarketProvider` interface
- **Separation of Concerns**: API routes, business logic, and data access are clearly separated

## Supported Supermarkets

- Kaufland
- EDEKA
- ALDI Nord
- Lidl
- Netto

## Decision Logic

The system ranks stores by:
1. **Coverage** (descending): Number of shopping list items available
2. **Total Cost** (ascending): Sum of all matched items

## Documentation

Detailed project documentation is available in the `PROMPTS/` directory:

- **PROBLEM_PROMPT.md**: Problem description and requirements
- **ARCHITECTURE_PROMPT.md**: System architecture and technology stack
- **API_CONTRACT_PROMPT.md**: OpenAPI specification (source of truth)
- **BACKEND_PROMPT.md**: Backend implementation guidelines
- **AI_DEV_PROMPT.md**: AI-assisted development workflow

## License

Private project - All rights reserved

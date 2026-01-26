# Grocery Decision Agent

A smart shopping assistant that helps you find the best supermarket for your shopping list based on price, distance, and product availability.

## Features

- 🛒 **Product Selection**: Choose from 30+ real German grocery products
- 📍 **Location-Based Search**: Find stores near you using address or coordinates
- 💰 **Price Comparison**: Compare prices across LIDL, EDEKA, Kaufland, and ALDI Nord
- 🎯 **Smart Ranking**: Stores ranked by coverage and total cost
- 🔄 **Substitute Suggestions**: Get alternatives for missing items
- 📊 **Detailed Results**: See matched items, prices, and base prices (EUR/kg, EUR/L)

## Tech Stack

- **Backend**: FastAPI (Python 3.11), SQLite, OpenFoodFacts API
- **Frontend**: React + TypeScript, Vite, TailwindCSS
- **Data**: 30 example products, 8 Berlin stores, simulated prices
- **DevOps**: Docker, Docker Compose, GitHub Actions CI

---

## Quick Start (Docker - Recommended)

### Prerequisites
- Docker and Docker Compose installed
- 5 minutes of your time

### Steps

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd supermarkt_agent
   ```

2. **Set up environment**
   ```bash
   cp .env.example .env
   ```

3. **Initialize the database**
   ```bash
   cd data
   python3 create_example.py
   cd ..
   ```

4. **Start the application**
   ```bash
   docker compose up --build
   ```

5. **Open the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Example Usage

1. **Select Products**:
   - Check boxes for: Weihenstephan Milch, Harry Toast, Kerrygold Butter, Frische Eier

2. **Enter Location**:
   - Street: `Giesensdorfer Straße`
   - Postal Code: `12207`
   - City: `Berlin`
   - Radius: `5 km`

3. **Click "Evaluate"**

4. **Expected Results**:
   - **Store Rankings**: LIDL Steglitz (cheapest), EDEKA Center Steglitz, etc.
   - **Coverage**: 4/4 items found
   - **Total Cost**: ~€15-20 depending on store
   - **Matched Items**: Product names, quantities, prices, base prices
   - **Auto-filled Coordinates**: Lat/Lon updated to Lichterfelde location

---

## Run Locally (Without Docker)

### Backend

```bash
cd backend

# Install dependencies
pip install uv
uv pip install -e .

# Start server
uvicorn app.main:app --port 8000
```

### Frontend

```bash
# Install dependencies
npm install

# Start dev server
npm run dev
```

### Database Setup

```bash
cd data

# Create example database with 30 products
python3 create_example.py

# Or ingest real products from OpenFoodFacts
python3 cli.py init-db --db grocery.db
python3 cli.py ingest-off --db grocery.db --pages 50
python3 cli.py simulate-prices --db grocery.db --per-store 10000 --seed 42
```

---

## Run Tests

### Backend Tests

```bash
cd backend
pytest -v
```

### Frontend Tests

```bash
npm test
```

---

## Project Structure

```
supermarkt_agent/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── core/        # Business logic
│   │   └── providers/   # Data providers
│   ├── tests/           # Backend tests
│   └── Dockerfile
├── src/                 # React frontend
│   ├── components/      # UI components
│   ├── api/            # API client
│   └── logic/          # Business logic
├── data/               # SQLite database & scripts
│   ├── schema.sql
│   ├── cli.py
│   ├── create_example.py
│   └── example_grocery.db
├── PROMPTS/            # Development prompts
├── docker-compose.yml
└── README.md
```

---

## API Endpoints

### Core Endpoints

- `GET /supermarkets` - List available supermarket chains
- `GET /products` - List available products (from database)
- `POST /evaluate` - Evaluate shopping list against stores

### Example Request

```bash
curl -X POST http://localhost:8000/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "shopping_list": ["Milk", "Bread", "Eggs"],
    "location": {
      "address": {
        "street": "Giesensdorfer Straße",
        "postal_code": "12207",
        "city": "Berlin",
        "country": "DE"
      }
    },
    "radius_km": 5,
    "enabled_supermarkets": ["LIDL", "EDEKA", "KAUFLAND", "ALDI_NORD"],
    "mode": "EXACT_ONLY"
  }'
```

---

## Database

### Example Database (30 Products)

The example database includes:
- **8 Berlin stores** (LIDL, EDEKA, Kaufland, ALDI Nord)
- **30 realistic products** (Weihenstephan Milk, Harry Toast, etc.)
- **240 prices** (30 products × 8 stores)
- **Deterministic pricing** (same seed = same prices)

### Price Simulation

Prices are generated with:
- **Category-based baselines**: Different ranges for dairy, produce, etc.
- **Chain multipliers**: ALDI Nord (0.95x), LIDL (0.97x), Kaufland (1.00x), EDEKA (1.07x)
- **Store noise**: ±3% random variation
- **Promotions**: ~8% of products on sale (5-25% discount)
- **Base prices**: EUR/kg or EUR/L when quantity is parseable

### Scaling Up

To use real products from OpenFoodFacts:

```bash
cd data
python3 cli.py init-db --db grocery.db
python3 cli.py ingest-off --db grocery.db --pages 50 --page-size 1000
python3 cli.py simulate-prices --db grocery.db --per-store 10000 --seed 42
```

This fetches ~50,000 products and generates realistic prices.

---

## Development

### Backend Development

```bash
cd backend

# Run with auto-reload
uvicorn app.main:app --reload --port 8000

# Run tests
pytest -v

# Run tests with coverage
pytest --cov=app tests/
```

### Frontend Development

```bash
# Run dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

---

## CI/CD

GitHub Actions automatically:
- ✅ Runs backend tests (pytest)
- ✅ Builds frontend
- ✅ Builds Docker images
- ✅ Verifies services start correctly

See `.github/workflows/ci.yml` for details.

---

## Environment Variables

### Backend

- `DATABASE_URL`: SQLite database path (default: `sqlite:////data/app.db`)

### Frontend

- `VITE_API_BASE_URL`: Backend API URL
  - Local: `http://localhost:8000`
  - Docker: `http://backend:8000`

---

## Troubleshooting

### Docker Issues

**Problem**: Frontend can't reach backend
```bash
# Check if services are running
docker compose ps

# Check logs
docker compose logs backend
docker compose logs frontend

# Restart services
docker compose down
docker compose up --build
```

**Problem**: Database not persisting
```bash
# Check volume
docker volume ls

# Recreate volume
docker compose down -v
docker compose up --build
```

### Local Development Issues

**Problem**: Port already in use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 5173
lsof -ti:5173 | xargs kill -9
```

**Problem**: Products not loading
```bash
# Verify database exists
ls -lh data/example_grocery.db

# Recreate database
cd data
python3 create_example.py
```

---

## Architecture

### Backend Architecture

```
FastAPI Application
├── API Layer (evaluate.py, products.py, supermarkets.py)
├── Core Logic (engine.py, parser.py, models.py)
└── Data Providers (real.py, mock.py)
```

### Frontend Architecture

```
React Application
├── Components (InputForm, ProductSelector, ResultsView)
├── API Client (client.ts, types.ts)
└── Business Logic (listParser.ts)
```

### Data Flow

1. User selects products and enters location
2. Frontend sends POST /evaluate request
3. Backend geocodes address (if needed)
4. Backend finds nearby stores
5. Backend matches products and calculates prices
6. Backend ranks stores by coverage and cost
7. Frontend displays results

---

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

---

## License

MIT License - See LICENSE file for details

---

## Acknowledgments

- **OpenFoodFacts**: Product data
- **Nominatim**: Geocoding service
- **Real Berlin Stores**: Store locations and addresses

---

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the PROMPTS/ folder for detailed specifications
3. Open an issue on GitHub

# Quick Start Guide

## 🚀 Get Started in 3 Minutes

### Option 1: Docker (Recommended)

```bash
# 1. Setup
./scripts/setup.sh

# 2. Start
docker compose up --build

# 3. Open
open http://localhost:5173
```

### Option 2: Local Development

```bash
# 1. Setup database
cd data && python3 create_example.py && cd ..

# 2. Start services
./scripts/run-local.sh

# 3. Open
open http://localhost:5173
```

## ✅ Verify Installation

```bash
./scripts/verify.sh
```

Should show:
- ✅ Backend is running
- ✅ Supermarkets endpoint working
- ✅ Products endpoint working (30 products)
- ✅ Frontend is running

## 📝 Example Usage

1. **Select Products** (check 3-4 items):
   - Weihenstephan Frische Vollmilch
   - Harry Vollkorn Toast
   - Kerrygold Original Irische Butter
   - Frische Eier aus Bodenhaltung

2. **Enter Location**:
   - Street: `Giesensdorfer Straße`
   - Postal Code: `12207`
   - City: `Berlin`
   - Radius: `5 km`

3. **Click "Evaluate"**

4. **See Results**:
   - Store rankings (LIDL Steglitz usually cheapest)
   - Coverage: 4/4 items
   - Total cost: ~€15-20
   - Coordinates auto-filled to Lichterfelde

## 🔧 Troubleshooting

### Services not starting?

```bash
# Check if ports are free
lsof -ti:8000 | xargs kill -9  # Kill backend
lsof -ti:5173 | xargs kill -9  # Kill frontend

# Restart
./scripts/run-local.sh
```

### Database missing?

```bash
cd data
python3 create_example.py
```

### Docker issues?

```bash
# Check Docker is running
docker info

# Rebuild
docker compose down
docker compose up --build
```

## 📚 Next Steps

- Read the full [README.md](../README.md)
- Explore [API Documentation](http://localhost:8000/docs)
- Check [PROMPTS/](../PROMPTS/) for detailed specs
- Run tests: `cd backend && pytest -v`

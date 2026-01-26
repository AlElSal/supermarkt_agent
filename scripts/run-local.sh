#!/bin/bash
# Local development script (without Docker)

set -e

echo "🛒 Grocery Decision Agent - Local Development"
echo "=============================================="
echo ""

# Check if database exists
if [ ! -f data/example_grocery.db ]; then
    echo "📊 Creating example database..."
    cd data
    python3 create_example.py
    cd ..
fi

# Start backend in background
echo "🚀 Starting backend..."
cd backend
uv run uvicorn app.main:app --port 8000 &
BACKEND_PID=$!
cd ..

# Wait for backend to start
echo "⏳ Waiting for backend to start..."
sleep 3

# Start frontend
echo "🎨 Starting frontend..."
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ Services started!"
echo ""
echo "Frontend: http://localhost:5173"
echo "Backend:  http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for interrupt
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM

wait

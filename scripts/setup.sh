#!/bin/bash
# Setup script for Grocery Decision Agent

set -e

echo "🛒 Grocery Decision Agent - Setup Script"
echo "=========================================="
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "⚠️  Docker is not running. Please start Docker Desktop and try again."
    echo ""
    echo "To run without Docker, use:"
    echo "  ./scripts/run-local.sh"
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✅ .env file created"
else
    echo "✅ .env file already exists"
fi

# Create data directory
echo "📁 Creating data directory..."
mkdir -p data
echo "✅ Data directory ready"

# Initialize database
echo "🗄️  Initializing database..."
if [ ! -f data/example_grocery.db ]; then
    cd data
    python3 create_example.py
    cd ..
    echo "✅ Database initialized with 30 products"
else
    echo "✅ Database already exists"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo "  docker compose up --build"
echo ""
echo "Then open:"
echo "  Frontend: http://localhost:5173"
echo "  Backend:  http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"

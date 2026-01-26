#!/bin/bash
# Verification script to check if everything is working

set -e

echo "🔍 Grocery Decision Agent - Verification"
echo "========================================="
echo ""

# Check backend
echo "Checking backend..."
if curl -s -f http://localhost:8000/ > /dev/null; then
    echo "✅ Backend is running"
else
    echo "❌ Backend is not responding"
    exit 1
fi

# Check supermarkets endpoint
echo "Checking /supermarkets endpoint..."
if curl -s -f http://localhost:8000/supermarkets | grep -q "supermarkets"; then
    echo "✅ Supermarkets endpoint working"
else
    echo "❌ Supermarkets endpoint failed"
    exit 1
fi

# Check products endpoint
echo "Checking /products endpoint..."
if curl -s -f http://localhost:8000/products | grep -q "products"; then
    echo "✅ Products endpoint working"
    PRODUCT_COUNT=$(curl -s http://localhost:8000/products | grep -o '"total":[0-9]*' | grep -o '[0-9]*')
    echo "   Found $PRODUCT_COUNT products"
else
    echo "❌ Products endpoint failed"
    exit 1
fi

# Check frontend
echo "Checking frontend..."
if curl -s -f http://localhost:5173/ > /dev/null; then
    echo "✅ Frontend is running"
else
    echo "❌ Frontend is not responding"
    exit 1
fi

echo ""
echo "🎉 All checks passed!"
echo ""
echo "You can now:"
echo "1. Open http://localhost:5173"
echo "2. Select products"
echo "3. Enter location: Giesensdorfer Straße, 12207, Berlin"
echo "4. Click 'Evaluate'"
echo "5. See results!"

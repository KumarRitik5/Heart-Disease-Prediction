#!/bin/bash

# Heart Disease Prediction - Quick Run Script
# Usage: chmod +x run.sh && ./run.sh

set -e

echo "╔════════════════════════════════════════════════════════╗"
echo "║  Heart Disease Prediction System - Quick Run Script   ║"
echo "╚════════════════════════════════════════════════════════╝"

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo ""
    echo "📦 Virtual environment not found. Creating..."
    python3 -m venv .venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "🔌 Activating virtual environment..."
source .venv/bin/activate
echo "✓ Virtual environment activated"

# Install dependencies
echo ""
echo "📚 Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"

# Check if model exists
if [ ! -f "model.pkl" ] || [ ! -f "scaler.pkl" ]; then
    echo ""
    echo "🤖 Training model (this may take a moment)..."
    python model_training.py
    echo "✓ Model trained successfully"
fi

# Start the API server
echo ""
echo "🚀 Starting API server..."
echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║                 API Server Running                     ║"
echo "║                                                        ║"
echo "║  📊 Interactive Docs:  http://localhost:8000/docs     ║"
echo "║  📖 Alternative Docs:  http://localhost:8000/redoc    ║"
echo "║  ❤️  Predict Endpoint:  http://localhost:8000/predict  ║"
echo "║                                                        ║"
echo "║  Press CTRL+C to stop the server                       ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Run the API server
python app.py

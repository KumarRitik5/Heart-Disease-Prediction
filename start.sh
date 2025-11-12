#!/bin/bash

# Heart Disease Prediction System - Start Both Servers
# This script starts both the frontend (port 5000) and backend (port 8000) servers

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Heart Disease Prediction System - Starting Servers      ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo -e "${YELLOW}⚠️  Virtual environment not found. Creating it...${NC}"
    python3 -m venv .venv
fi

# Activate virtual environment
echo -e "${YELLOW}📦 Activating virtual environment...${NC}"
source .venv/bin/activate

# Install/update requirements (optional - comment out if you want faster startup)
# pip install -q -r requirements.txt

echo ""
echo -e "${GREEN}✅ Environment ready${NC}"
echo ""

# Function to handle cleanup on exit
cleanup() {
    echo ""
    echo -e "${YELLOW}🛑 Shutting down servers...${NC}"
    # Kill background processes
    jobs -p | xargs -r kill 2>/dev/null || true
    echo -e "${GREEN}✅ Servers stopped${NC}"
}

# Set trap to cleanup on exit
trap cleanup EXIT

# Start Backend API Server (Port 8000)
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}🚀 Starting Enhanced Backend API Server (Port 8000)...${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
uvicorn app_v2:app --host 0.0.0.0 --port 8000 --reload > backend.log 2>&1 &
BACKEND_PID=$!
echo -e "${GREEN}✅ Enhanced Backend started (PID: $BACKEND_PID)${NC}"
echo ""

# Give backend time to start
sleep 2

# Start Frontend Server (Port 5000)
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}🚀 Starting Frontend Web Server (Port 5000)...${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
python -m http.server 5000 > frontend.log 2>&1 &
FRONTEND_PID=$!
echo -e "${GREEN}✅ Frontend started (PID: $FRONTEND_PID)${NC}"
echo ""

# Give frontend time to start
sleep 1

# Display connection information
echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║           ✅ BOTH SERVERS ARE RUNNING! ✅                 ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${BLUE}📍 FRONTEND WEB INTERFACE:${NC}"
echo -e "   🌐 ${GREEN}http://localhost:5000${NC}"
echo ""
echo -e "${BLUE}📍 BACKEND API SERVER:${NC}"
echo -e "   🔌 ${GREEN}http://localhost:8000${NC}"
echo ""
echo -e "${BLUE}📍 API DOCUMENTATION:${NC}"
echo -e "   📚 ${GREEN}http://localhost:8000/docs${NC}"
echo ""
echo -e "${BLUE}📍 HEALTH CHECK:${NC}"
echo -e "   💚 ${GREEN}http://localhost:8000/health${NC}"
echo ""
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}💡 Press CTRL+C to stop both servers${NC}"
echo -e "${YELLOW}💡 Logs available in: backend.log and frontend.log${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Wait for both processes to complete (they run indefinitely)
wait


@echo off
REM Heart Disease Prediction - Quick Run Script for Windows
REM Usage: run.bat

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  Heart Disease Prediction System - Quick Run Script   ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Get the script directory
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

REM Check if virtual environment exists
if not exist ".venv" (
    echo.
    echo 📦 Virtual environment not found. Creating...
    python -m venv .venv
    echo ✓ Virtual environment created
)

REM Activate virtual environment
echo.
echo 🔌 Activating virtual environment...
call .venv\Scripts\activate.bat
echo ✓ Virtual environment activated

REM Install dependencies
echo.
echo 📚 Installing dependencies...
pip install -q -r requirements.txt
echo ✓ Dependencies installed

REM Check if model exists
if not exist "model.pkl" (
    echo.
    echo 🤖 Training model (this may take a moment)...
    python model_training.py
    echo ✓ Model trained successfully
)

REM Start the API server
echo.
echo 🚀 Starting API server...
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║                 API Server Running                     ║
echo ║                                                        ║
echo ║  📊 Interactive Docs:  http://localhost:8000/docs     ║
echo ║  📖 Alternative Docs:  http://localhost:8000/redoc    ║
echo ║  ❤️  Predict Endpoint:  http://localhost:8000/predict  ║
echo ║                                                        ║
echo ║  Press CTRL+C to stop the server                       ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Run the API server
python app.py

pause

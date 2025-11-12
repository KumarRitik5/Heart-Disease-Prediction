@echo off
REM Heart Disease Prediction System - Start Both Servers
REM This script starts both the frontend (port 5000) and backend (port 8000) servers

setlocal enabledelayedexpansion

set PROJECT_DIR=%~dp0
cd /d "%PROJECT_DIR%"

color 0B
cls

echo.
echo ============================================================
echo    Heart Disease Prediction System - Starting Servers
echo ============================================================
echo.

REM Check if virtual environment exists
if not exist ".venv\" (
    echo Creating virtual environment...
    python -m venv .venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Servers starting...
echo.

REM Start Backend API Server (Port 8000)
echo ============================================================
echo Starting Backend API Server (Port 8000)...
echo ============================================================
start "Backend API (8000)" /MIN cmd /c "uvicorn app:app --host 0.0.0.0 --port 8000 --reload 1>backend.log 2>&1"
timeout /t 2 /nobreak

echo.

REM Start Frontend Server (Port 5000)
echo ============================================================
echo Starting Frontend Web Server (Port 5000)...
echo ============================================================
start "Frontend (5000)" /MIN cmd /c "python -m http.server 5000 1>frontend.log 2>&1"
timeout /t 1 /nobreak

echo.
echo ============================================================
echo            BOTH SERVERS ARE RUNNING!
echo ============================================================
echo.
echo FRONTEND WEB INTERFACE:
echo   http://localhost:5000
echo.
echo BACKEND API SERVER:
echo   http://localhost:8000
echo.
echo API DOCUMENTATION:
echo   http://localhost:8000/docs
echo.
echo HEALTH CHECK:
echo   http://localhost:8000/health
echo.
echo ============================================================
echo.
echo Logs available in: backend.log and frontend.log
echo.
echo To stop servers: Close the terminal windows or use Task Manager
echo.
pause

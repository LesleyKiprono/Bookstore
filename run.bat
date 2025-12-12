@echo off
REM Start Film Library Application
REM This script runs both the Flask backend and the desktop GUI (PySide6)

echo ====================================
echo 🎬 Film Library - Startup Script
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [1/3] Checking dependencies...
python -c "import flask, PySide6, requests" >nul 2>&1
if %errorlevel% neq 0 (
    echo [2/3] Installing dependencies...
    python -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo [2/3] Starting Flask Backend...
start "Backend" cmd /k "python app\app.py"
timeout /t 3 >nul

echo [3/3] Starting GUI...
python gui.py

pause

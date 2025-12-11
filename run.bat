@echo off
REM Start Film Library Application
REM This script runs both the Flask backend and PyQt5 GUI

echo ====================================
echo 🎬 Film Library - Startup Script
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org
    pause
    exit /b 1
)

echo [1/3] Checking dependencies...
python -m pip list | find "Flask" >nul
if %errorlevel% neq 0 (
    echo [2/3] Installing dependencies...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo [2/3] Starting Flask Backend...
start cmd /k "python app/app.py"
timeout /t 3

echo [3/3] Starting PyQt5 GUI...
python gui.py

pause

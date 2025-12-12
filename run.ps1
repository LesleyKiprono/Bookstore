# Film Library Startup Script for PowerShell
Write-Host "====================================" -ForegroundColor Cyan
Write-Host "🎬 Film Library - Startup Script" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    python --version 2>$null | Out-Null
    Write-Host "[✓] Python found" -ForegroundColor Green
} catch {
    Write-Host "[✗] Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.7+ from https://www.python.org" -ForegroundColor Red
    pause
    exit 1
}

# Check and install dependencies
Write-Host "[1/3] Checking dependencies..." -ForegroundColor Yellow
$hasDeps = python -c "import flask, PySide6, requests" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "[2/3] Installing dependencies..." -ForegroundColor Yellow
    python -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[✗] Failed to install dependencies" -ForegroundColor Red
        pause
        exit 1
    }
}

# Start Flask backend in background
Write-Host "[2/3] Starting Flask Backend on port 5000..." -ForegroundColor Yellow
$backendProcess = Start-Process -FilePath python -ArgumentList "app/app.py" -PassThru
Write-Host "[✓] Backend started (PID: $($backendProcess.Id))" -ForegroundColor Green

# Wait briefly for backend to initialize
Start-Sleep -Seconds 2

# Start GUI (PySide6)
Write-Host "[3/3] Starting GUI..." -ForegroundColor Yellow
try {
    python gui.py
} catch {
    Write-Host "[✗] Failed to start GUI: $_" -ForegroundColor Red
} finally {
    # Kill backend process when GUI closes
    if ($backendProcess -and !$backendProcess.HasExited) {
        Write-Host "Shutting down backend..." -ForegroundColor Yellow
        Stop-Process -Id $backendProcess.Id -Force
    }
}

Write-Host ""
Write-Host "Goodbye!" -ForegroundColor Cyan

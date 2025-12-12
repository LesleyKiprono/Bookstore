# 🎬 Film Library - Quick Start Guide

## ⚡ Fastest Way to Run

### Option 1: PowerShell (Recommended for Windows)
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force
.\run.ps1
```

### Option 2: Command Prompt (Batch File)
```cmd
cd c:\Users\Lesley\OneDrive\Documents\Bookstore
run.bat
```

# 🎬 Film Library - Quick Start

Fastest ways to run (Windows):

PowerShell (recommended):

```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force
.\run.ps1
```

Command Prompt (batch):

```cmd
cd c:\Users\Lesley\OneDrive\Documents\Bookstore
run.bat
```

Manual steps (if you prefer full control):

```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Start the backend (terminal 1):

```powershell
python app\app.py
```

Start the GUI (terminal 2):

```powershell
python gui.py
```

Notes
-----
- GUI default API URL: `http://127.0.0.1:5000/api`.
- If the GUI cannot connect, start the backend manually or click the GUI's "Start Backend" button.
- Films are persisted to `data/films.json`.
- The current model includes `summary` (short synopsis) and does not include `cast` or `description` fields.

Troubleshooting
---------------
- If `PySide6` fails to install or import, run:

```powershell
python -m pip install -r requirements.txt
```

- To check PySide6 availability:

```powershell
python -c "import PySide6; print(PySide6.__version__)"
```

That's it — run `.
un.ps1` or `run.bat` to get started quickly.
## Troubleshooting

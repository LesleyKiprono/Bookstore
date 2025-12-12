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

### Option 3: Manual Setup (Full Control)

**Step 1: Install Dependencies**
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
pip install -r requirements.txt
```

**Step 2: Start Backend (Terminal 1)**
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
python app/app.py
```
Wait for the message: `Running on http://127.0.0.1:5000`

**Step 3: Start GUI (Terminal 2)**
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
python gui.py
```
# 🎬 Film Library - Quick Start Guide

## Quick Start (Windows)

1) Open PowerShell and change to the project folder:

```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
```

2) (Optional but recommended) Create and activate a virtual environment:

```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
```

3) Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4) Start the backend (keep this terminal open):

```powershell
python app\app.py
```

5) Start the GUI in a second terminal:

```powershell
python gui.py
```

The GUI connects to `http://127.0.0.1:5000` by default.

## Run script shortcuts

- PowerShell: `.\run.ps1`
- Batch: `run.bat`

## Troubleshooting

- ModuleNotFoundError for `PySide6`:

```powershell
python -m pip install -r requirements.txt
```

- GUI won't open:

```powershell
python -c "import PySide6; print(PySide6.__version__)"
```

- Backend connection errors in GUI:
  - Ensure `app\app.py` is running and listening on port 5000.
  - Click "Refresh" in the GUI.

## Notes

- The project persists films to `data/films.json`.
- The GUI fields are: Title, Director, Year, Duration, Rating, Genres.
- The `cast` and `description` fields were removed (film-only simplified model).

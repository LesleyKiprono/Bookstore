# 🎬 Film Library - Desktop Application

A small local film metadata manager implemented in Python with a Flask REST API backend and a PySide6 desktop GUI frontend.

## Highlights

- PySide6 desktop GUI with a warm brown theme and Times New Roman as the application font.
- Flask backend (REST API) with JSON persistence at `data/films.json`.
- Browse, add, and delete films; view a short `summary` in the details panel.
- GUI includes a `Start Backend` button to help launch the Flask server if it isn't already running.

## Seeded Films

On first run the backend seeds several films into `data/films.json`:

- The Shawshank Redemption (1994)
- The Godfather (1972)
- The Dark Knight (2008)
- Joker (2019)
- Chronicle (2012)
- Whiplash (2014)
- The Darkest Minds (2018)
- Taxi Driver (1976)

## Quick start (Windows)

1. Open PowerShell and change to the project folder:

```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
```

2. (Optional) Create and activate a virtual environment:

```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. Start the backend (keep this terminal open) or use the GUI's Start Backend button:

```powershell
python app\app.py
```

5. Start the GUI in another terminal:

```powershell
python gui.py
```

The GUI connects to `http://127.0.0.1:5000/api` by default.

## Project layout

```
Bookstore/
├── requirements.txt
├── README.md
├── QUICKSTART.md
├── run.ps1
├── run.bat
├── gui.py
├── data/
│   └── films.json
└── app/
    └── app.py
```

## API (brief)

- GET `/api/films` — list films
- GET `/api/films/<id>` — get film by id
- GET `/api/films/category/<category>` — filter by genre/category
- POST `/api/films` — create film (JSON body)
- DELETE `/api/films/<id>` — remove film

## Model

Film objects use the following fields:

- `id` (number)
- `title` (string)
- `director` (string)
- `year` (number)
- `duration` (number: minutes)
- `rating` (number)
- `genre` (array of strings)
- `summary` (string, optional)

## Notes & troubleshooting

- If the GUI cannot connect to the backend, either start the backend manually (`python app/app.py`) or click the GUI's "Start Backend" button. The backend writes to `data/films.json`.
- If dependencies fail to install, run:

```powershell
python -m pip install -r requirements.txt
```

- The GUI uses PySide6 which provides prebuilt wheels for most modern Windows Python versions; building PyQt5 from source can require Visual Studio build tools.

---

If you want a shorter developer README, an API reference, or a CONTRIBUTING guide, tell me which and I'll add it.

Enjoy! 🎥
# 🎬 Film Library - Desktop Application

A full-stack application for managing and browsing film metadata with a Python Flask REST API backend and a PySide6 desktop GUI frontend.

## Features

✨ **GUI Frontend (PySide6)**
- Modern desktop application with tabbed interface
- Browse films in an organized table view
- Detailed film information panel (director, year, genres, rating)
- Add new films with a simple form (title, director, year, duration, rating, genres)
*** Begin Patch
*** End Patch
- Styled interface with purple/blue theme

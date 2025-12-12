# 🎬 Film Library - Desktop Application

A full-stack application for managing and browsing film metadata with a Python Flask REST API backend and a PySide6 desktop GUI frontend.

## Features

✨ **GUI Frontend (PySide6)**
- Modern desktop application with tabbed interface
- Browse films in an organized table view
- Detailed film information panel (director, year, genres, rating)
- Add new films with a simple form (title, director, year, duration, rating, genres)
- Delete films from the library
- Networked desktop client that talks to the local Flask backend
- Styled interface with purple/blue theme

🔧 **Backend (Flask REST API)**
- RESTful API built with Python Flask
- CRUD operations for films (list, get, create, delete)
- Pre-populated seed data on first run and persistent JSON storage at `data/films.json`
- CORS enabled for requests
- Genre-based filtering

## Pre-populated Films

The application will seed a small set of films on first run and persist all changes to `data/films.json`.

## Installation & Setup

### Prerequisites
- Python 3.8 or higher (3.13 confirmed working in the project venv)
- pip (Python package manager)

### Quick Start

1. Install dependencies (preferably inside a virtual environment):
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
python -m pip install -r requirements.txt
```

2. Start the backend (keep this terminal open):
```powershell
python app\app.py
```

3. Start the GUI in a second terminal:
```powershell
python gui.py
```

The GUI will connect to `http://127.0.0.1:5000` by default.

### Running Separately

**Terminal 1 - Flask Backend:**
```powershell
cd app
python app.py
```
Backend will run on: `http://localhost:5000`

**Terminal 2 - GUI:**
```powershell
python gui.py
```
GUI window opens immediately

## Usage

### Browsing Films
- The main table lists all films with ID, Title, Director, Year, Rating, and Genres.
- Select a film to view details in the details panel.

### Viewing Film Details
- The details panel shows Title, Director, Year, Duration, Rating, and Genres.

### Adding a New Film
1. Open the "Add New Film" tab
2. Fill in the fields (Title and Director are required)
3. Add one or more genres with the "Add Genre" button
4. Click the "Add Film to Library" button to save

### Deleting a Film
1. Select a film in the table
2. Click "Delete Selected Film" and confirm

## API Endpoints

### GET /api/films
Get all films in the library
```
Response: Array of film objects
```

### GET /api/films/:id
Get a specific film by ID
```
Response: Single film object
```

### GET /api/films/genre/:genre
Get films by genre
```
Response: Array of film objects matching the genre
```

### POST /api/films
Create a new film
```
Body: {
  title: string (required),
  director: string (required),
  year: number,
  genre: array,
  rating: number,
  duration: number
}
Response: Created film object with ID
```

### PUT /api/films/:id
Update a film
```
Body: Partial film object with fields to update
Response: Updated film object
```

### DELETE /api/films/:id
Delete a film
```
Response: Deleted film object
```

## Project Structure

```
Bookstore/
├── requirements.txt              (Python dependencies)
├── README.md
├── gui.py                        (PySide6 Desktop Application)
├── data/
│   └── films.json                (JSON persistence for films)
└── app/
  └── app.py                    (Flask REST API Backend)
```

## Technology Stack

**Frontend:**
- PySide6 (Desktop GUI framework)
- Python 3
- Requests library (HTTP client)

**Backend:**
- Python 3
- Flask (web framework)
- Flask-CORS (cross-origin support)
- JSON file persistence (`data/films.json`)

## Styling

The application features:
- Purple/blue gradient color scheme
- Smooth transitions and hover effects
- Responsive grid layouts
- Mobile-friendly design
- Card-based UI for film browsing

## Future Enhancements

- Add MongoDB/PostgreSQL for persistent data storage
- User authentication and accounts
- Rating and review system
- Search and advanced filtering
- Film trailer embedding
- Movie posters and images
- Watchlist feature
- Social sharing capabilities

## GUI Features

### Browse Films Tab
- **Table View**: See all films with ID, Title, Director, Year, Rating, and Genres
- **Film Details Panel**: Click on any film to see complete information
- **Refresh Button**: Reload films from the backend
- **Delete Film**: Remove selected film with confirmation

### Add New Film Tab
- **Title & Director**: Required fields for every film
- **Year, Duration, Rating**: Numeric inputs
- **Genres**: Add multiple genres (Drama, Action, Sci-Fi, etc.)
- **Submit**: Add the film to the library with one click

## Troubleshooting

### "Connection refused" error
- Make sure the Flask backend is running: `python app/app.py`
- Check that port 5000 is not in use
- Wait a moment for the backend to start

### If GUI dependencies fail to install
Prefer using the provided `requirements.txt` which installs `PySide6`:
```powershell
pip install -r requirements.txt
```
Note: building `PyQt5` on some systems can require Microsoft C++ build tools; `PySide6` usually provides prebuilt wheels for modern Python versions.

### Port 5000 already in use
Edit `app/app.py` and change the port:
```python
app.run(debug=True, port=5001)
```

### Backend won't start
- Ensure Python is installed: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt`

### GUI crashes or won't open
- Verify `PySide6` is installed: `pip install -r requirements.txt`
- Ensure requests library is installed: `pip install requests`

## Usage Guide

1. **Start Backend**: Run `python app/app.py` in one terminal
2. **Start GUI**: Run `python gui.py` in another terminal
3. **Browse Films**: See seeded films and any you add in the table
4. **View Details**: Click any film to see full information
5. **Add Film**: Go to "Add New Film" tab and fill the form
6. **Delete Film**: Select a film and click "Delete Selected Film"
7. **Add Genres**: Type in the field and click "Add" button

## License

This project is open source and available for educational purposes.

---

Enjoy managing your film library! 🎥✨

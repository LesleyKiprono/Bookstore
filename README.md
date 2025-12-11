# 🎬 Film Library - Desktop Application

A full-stack application for managing and browsing film metadata with a Python Flask REST API backend and a PyQt5 desktop GUI frontend.

## Features

✨ **GUI Frontend (PyQt5)**
- Modern desktop application with tabbed interface
- Browse films in an organized table view
- Detailed film information panel (director, year, genres, cast, rating, description)
- Add new films with comprehensive metadata form
- Delete films from the library
- Real-time data synchronization with backend
- Beautiful styled interface with purple/blue theme

🔧 **Backend (Flask REST API)**
- RESTful API built with Python Flask
- Complete CRUD operations for films
- Pre-populated with 8 classic films
- CORS enabled for requests
- Genre-based filtering
- In-memory data storage (upgradeable to database)

## Pre-populated Films

The database comes with 8 classic films:
1. The Shawshank Redemption (1994)
2. The Godfather (1972)
3. The Dark Knight (2008)
4. Pulp Fiction (1994)
5. Forrest Gump (1994)
6. Inception (2010)
7. The Matrix (1999)
8. Interstellar (2014)

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Quick Start (2 Steps)

1. Install dependencies:
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
pip install -r requirements.txt
```

2. Run the application (opens both backend and GUI):
```powershell
python gui.py
```

Then in another terminal, start the Flask backend:
```powershell
python app/app.py
```

The GUI will connect to the backend automatically!

### Running Separately

**Terminal 1 - Flask Backend:**
```powershell
cd app
python app.py
```
Backend will run on: `http://localhost:5000`

**Terminal 2 - PyQt5 GUI:**
```powershell
python gui.py
```
GUI window opens immediately

## Usage

### Browsing Films
- The home page displays all available films in a grid
- Click on any film card to view detailed information
- Each card shows the title, director, year, rating, and genres

### Viewing Film Details
- Click a film card to see the full details panel on the right
- View complete information including:
  - Full description
  - Cast members
  - Duration and rating
  - All genres

### Adding a New Film
1. Click the "+ Add New Film" button at the top
2. Fill in the film information:
   - Title (required)
   - Director (required)
   - Year
   - Duration (in minutes)
   - Rating (0-10)
   - Description
   - Genres (add multiple by clicking "Add")
   - Cast members (add multiple by clicking "Add")
3. Click "Add Film" to save

### Deleting a Film
1. Select a film by clicking on it
2. In the detail panel, click "Delete Film"
3. Confirm the deletion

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
  description: string,
  duration: number,
  cast: array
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
├── gui.py                        (PyQt5 Desktop Application)
└── app/
    └── app.py                    (Flask REST API Backend)
```

## Technology Stack

**Frontend:**
- PyQt5 (Desktop GUI framework)
- Python 3
- Requests library (HTTP client)

**Backend:**
- Python 3
- Flask (web framework)
- Flask-CORS (cross-origin support)
- In-memory storage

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
- **Description**: Multi-line text for film synopsis
- **Genres**: Add multiple genres (Drama, Action, Sci-Fi, etc.)
- **Cast**: Add multiple actors
- **Submit**: Add the film to the library with one click

## Troubleshooting

### "Connection refused" error
- Make sure the Flask backend is running: `python app/app.py`
- Check that port 5000 is not in use
- Wait a moment for the backend to start

### PyQt5 installation fails
```powershell
pip install PyQt5 --upgrade
```

### Port 5000 already in use
Edit `app/app.py` and change the port:
```python
app.run(debug=True, port=5001)
```

### Backend won't start
- Ensure Python is installed: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt`

### GUI crashes or won't open
- Try updating PyQt5: `pip install --upgrade PyQt5`
- Ensure requests library is installed: `pip install requests`

## Usage Guide

1. **Start Backend**: Run `python app/app.py` in one terminal
2. **Start GUI**: Run `python gui.py` in another terminal
3. **Browse Films**: See all 8 pre-loaded films in the table
4. **View Details**: Click any film to see full information
5. **Add Film**: Go to "Add New Film" tab and fill the form
6. **Delete Film**: Select a film and click "Delete Selected Film"
7. **Add Genres/Cast**: Type in the field and click "Add" button

## License

This project is open source and available for educational purposes.

---

Enjoy managing your film library! 🎥✨

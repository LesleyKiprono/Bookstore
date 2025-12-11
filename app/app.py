from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import json
import threading

app = Flask(__name__)
CORS(app)

# Persistent storage setup
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_DIR = os.path.join(ROOT, 'data')
os.makedirs(DATA_DIR, exist_ok=True)
DATA_FILE = os.path.join(DATA_DIR, 'films.json')
LOCK = threading.Lock()

# Default films (will be written to disk on first run)
DEFAULT_FILMS = [
    {
        "id": 1,
        "title": "The Shawshank Redemption",
        "director": "Frank Darabont",
        "year": 1994,
        "genre": ["Drama"],
        "rating": 9.3,
        "description": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
        "duration": 142,
        "cast": ["Tim Robbins", "Morgan Freeman"]
    },
    {
        "id": 2,
        "title": "The Godfather",
        "director": "Francis Ford Coppola",
        "year": 1972,
        "genre": ["Crime", "Drama"],
        "rating": 9.2,
        "description": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant youngest son.",
        "duration": 175,
        "cast": ["Marlon Brando", "Al Pacino"]
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "director": "Christopher Nolan",
        "year": 2008,
        "genre": ["Action", "Crime", "Drama"],
        "rating": 9.0,
        "description": "When the menace known as the Joker wreaks havoc on Gotham, Batman must accept one of the greatest tests.",
        "duration": 152,
        "cast": ["Christian Bale", "Heath Ledger"]
    }
]


def load_films():
    with LOCK:
        if not os.path.exists(DATA_FILE):
            save_films(DEFAULT_FILMS)
            return list(DEFAULT_FILMS)
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            # if corrupted, restore defaults
            save_films(DEFAULT_FILMS)
            return list(DEFAULT_FILMS)


def save_films(films):
    with LOCK:
        tmp = DATA_FILE + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(films, f, indent=2, ensure_ascii=False)
        os.replace(tmp, DATA_FILE)


def next_id(films):
    if not films:
        return 1
    return max(f['id'] for f in films) + 1


# ==================== Routes ====================


@app.route('/api/films', methods=['GET'])
def get_films():
    """List all films. Optional query param: name=<exact name> to search exact match."""
    name = request.args.get('name')
    films = load_films()
    if name:
        result = [f for f in films if f.get('title') == name]
        return jsonify(result)
    return jsonify(films)


@app.route('/api/films/<int:film_id>', methods=['GET'])
def get_film(film_id):
    films = load_films()
    film = next((f for f in films if f['id'] == film_id), None)
    if not film:
        return jsonify({'message': 'Film not found'}), 404
    return jsonify(film)


@app.route('/api/films/category/<category>', methods=['GET'])
def films_by_category(category):
    # since this is film-only library, we return all films when category==Film, else empty list
    if category.lower() != 'film':
        return jsonify([])
    return jsonify(load_films())


@app.route('/api/films', methods=['POST'])
def create_film():
    data = request.get_json() or {}
    if not data.get('title') or not data.get('director'):
        return jsonify({'message': 'title and director required'}), 400
    films = load_films()
    film = {
        'id': next_id(films),
        'title': data.get('title'),
        'director': data.get('director'),
        'year': data.get('year', 0),
        'genre': data.get('genre', []),
        'rating': data.get('rating', 0),
        'description': data.get('description', ''),
        'duration': data.get('duration', 0),
        'cast': data.get('cast', [])
    }
    films.append(film)
    save_films(films)
    return jsonify(film), 201


@app.route('/api/films/<int:film_id>', methods=['DELETE'])
def delete_film(film_id):
    films = load_films()
    film = next((f for f in films if f['id'] == film_id), None)
    if not film:
        return jsonify({'message': 'Film not found'}), 404
    films = [f for f in films if f['id'] != film_id]
    save_films(films)
    return jsonify({'message': 'deleted'})


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'Backend is running!'})


if __name__ == '__main__':
    print('Film Library API (persistent) running on http://localhost:5000')
    # Run without the reloader to avoid forked child processes that can interfere
    # with background process management in this environment.
    app.run(host='127.0.0.1', debug=False, port=5000)

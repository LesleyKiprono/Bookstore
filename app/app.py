from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory film database
films = [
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
    },
    {
        "id": 4,
        "title": "Pulp Fiction",
        "director": "Quentin Tarantino",
        "year": 1994,
        "genre": ["Crime", "Drama"],
        "rating": 8.9,
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.",
        "duration": 154,
        "cast": ["John Travolta", "Uma Thurman", "Samuel L. Jackson"]
    },
    {
        "id": 5,
        "title": "Forrest Gump",
        "director": "Robert Zemeckis",
        "year": 1994,
        "genre": ["Drama", "Romance"],
        "rating": 8.8,
        "description": "The presidencies of Kennedy and Johnson unfold through the perspective of an Alabama man with an IQ of 75.",
        "duration": 142,
        "cast": ["Tom Hanks", "Sally Field", "Gary Sinise"]
    },
    {
        "id": 6,
        "title": "Inception",
        "director": "Christopher Nolan",
        "year": 2010,
        "genre": ["Action", "Sci-Fi", "Thriller"],
        "rating": 8.8,
        "description": "A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.",
        "duration": 148,
        "cast": ["Leonardo DiCaprio", "Marion Cotillard", "Ellen Page"]
    },
    {
        "id": 7,
        "title": "The Matrix",
        "director": "Lana Wachowski, Lilly Wachowski",
        "year": 1999,
        "genre": ["Action", "Sci-Fi"],
        "rating": 8.7,
        "description": "A computer hacker learns from mysterious rebels about the true nature of reality and his role in the war against its controllers.",
        "duration": 136,
        "cast": ["Keanu Reeves", "Laurence Fishburne", "Carrie-Anne Moss"]
    },
    {
        "id": 8,
        "title": "Interstellar",
        "director": "Christopher Nolan",
        "year": 2014,
        "genre": ["Adventure", "Drama", "Sci-Fi"],
        "rating": 8.6,
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
        "duration": 169,
        "cast": ["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain"]
    }
]

next_id = len(films) + 1

# ==================== Routes ====================

# Get all films (API)
@app.route('/api/films', methods=['GET'])
def get_films():
    return jsonify(films)

# Get film by ID (API)
@app.route('/api/films/<int:film_id>', methods=['GET'])
def get_film(film_id):
    film = next((f for f in films if f['id'] == film_id), None)
    if not film:
        return jsonify({"message": "Film not found"}), 404
    return jsonify(film)

# Get films by genre (API)
@app.route('/api/films/genre/<genre>', methods=['GET'])
def get_films_by_genre(genre):
    genre_films = [f for f in films if genre.lower() in [g.lower() for g in f['genre']]]
    return jsonify(genre_films)

# Create new film (API)
@app.route('/api/films', methods=['POST'])
def create_film():
    global next_id
    data = request.get_json()
    
    if not data.get('title') or not data.get('director'):
        return jsonify({"message": "Title and director are required"}), 400
    
    new_film = {
        "id": next_id,
        "title": data.get('title'),
        "director": data.get('director'),
        "year": data.get('year', 0),
        "genre": data.get('genre', []),
        "rating": data.get('rating', 0),
        "description": data.get('description', ''),
        "duration": data.get('duration', 0),
        "cast": data.get('cast', [])
    }
    
    films.append(new_film)
    next_id += 1
    return jsonify(new_film), 201

# Update film (API)
@app.route('/api/films/<int:film_id>', methods=['PUT'])
def update_film(film_id):
    film = next((f for f in films if f['id'] == film_id), None)
    if not film:
        return jsonify({"message": "Film not found"}), 404
    
    data = request.get_json()
    
    if 'title' in data:
        film['title'] = data['title']
    if 'director' in data:
        film['director'] = data['director']
    if 'year' in data:
        film['year'] = data['year']
    if 'genre' in data:
        film['genre'] = data['genre']
    if 'rating' in data:
        film['rating'] = data['rating']
    if 'description' in data:
        film['description'] = data['description']
    if 'duration' in data:
        film['duration'] = data['duration']
    if 'cast' in data:
        film['cast'] = data['cast']
    
    return jsonify(film)

# Delete film (API)
@app.route('/api/films/<int:film_id>', methods=['DELETE'])
def delete_film(film_id):
    global films
    film = next((f for f in films if f['id'] == film_id), None)
    if not film:
        return jsonify({"message": "Film not found"}), 404
    
    films = [f for f in films if f['id'] != film_id]
    return jsonify(film)

# Health check (API)
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "Backend is running!"})

if __name__ == '__main__':
    print("🎬 Film Library API running on http://localhost:5000")
    app.run(debug=True, port=5000)

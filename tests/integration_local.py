from app.app import app
import json
import os

client = app.test_client()

r = client.get('/api/health')
print('health', r.status_code, r.json)

# Get initial films
r = client.get('/api/films')
print('GET /films', r.status_code)
initial = r.get_json()
print('initial count', len(initial))

# Create test film
film = {
    'title': 'LOCAL_TEST',
    'director': 'Tester',
    'year': 2025,
    'duration': 100,
    'rating': 7.5,
    'genre': ['LocalTest']
}

r = client.post('/api/films', json=film)
print('POST', r.status_code)
created = r.get_json()
print('created id', created.get('id'))

# Verify file persisted
data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'films.json')
with open(data_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
ids = [d['id'] for d in data]
print('ids contains created?', created['id'] in ids)

# Delete created film
r = client.delete(f"/api/films/{created['id']}")
print('DELETE', r.status_code)

with open(data_file, 'r', encoding='utf-8') as f:
    data2 = json.load(f)
ids2 = [d['id'] for d in data2]
print('present after delete?', created['id'] in ids2)

print('local integration completed')

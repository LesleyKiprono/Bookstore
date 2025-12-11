import requests
import time
import os
import json

BASE = 'http://127.0.0.1:5000/api'

# wait for health
for i in range(20):
    try:
        r = requests.get(f'{BASE}/health', timeout=2)
        if r.status_code == 200:
            print('backend: healthy')
            break
    except Exception as e:
        print('waiting for backend...', e)
    time.sleep(0.5)
else:
    raise SystemExit('backend did not start')

# get initial films
r = requests.get(f'{BASE}/films')
print('GET /films status', r.status_code)
initial = r.json()
print('initial count', len(initial))

# create a test film
title = f'TEST_PERSIST_{int(time.time())}'
film = {
    'title': title,
    'director': 'Tester',
    'year': 2025,
    'duration': 100,
    'rating': 7.5,
    'genre': ['Test']
}

r = requests.post(f'{BASE}/films', json=film)
print('POST status', r.status_code, r.text)
if r.status_code != 201:
    raise SystemExit('failed to create test film')
created = r.json()
print('created id', created.get('id'))

# query by exact name
r = requests.get(f"{BASE}/films?name={title}")
print('search status', r.status_code, 'found', len(r.json()))

# check persistence file
data_file = os.path.join('data','films.json')
with open(data_file, 'r', encoding='utf-8') as f:
    data = json.load(f)
ids = [d['id'] for d in data]
print('ids in file (last 5):', ids[-5:])
assert created['id'] in ids, 'created id not in data file'

# delete the created film
r = requests.delete(f"{BASE}/films/{created['id']}")
print('delete status', r.status_code, r.text)

# confirm removed from file
with open(data_file, 'r', encoding='utf-8') as f:
    data2 = json.load(f)
ids2 = [d['id'] for d in data2]
print('created id present after delete?', created['id'] in ids2)

print('integration test completed')

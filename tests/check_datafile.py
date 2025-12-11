import os
from app.app import DATA_FILE, load_films, save_films
import json

print('CWD:', os.getcwd())
print('DATA_FILE:', DATA_FILE)
print('DATA_DIR exists:', os.path.exists(os.path.dirname(DATA_FILE)))
print('DATA_FILE exists before:', os.path.exists(DATA_FILE))

# Try to load films (should create file if missing)
try:
    films = load_films()
    print('Loaded films count:', len(films))
except Exception as e:
    print('load_films error:', type(e).__name__, e)

print('DATA_FILE exists after:', os.path.exists(DATA_FILE))
if os.path.exists(os.path.dirname(DATA_FILE)):
    print('Contents of data dir:')
    for name in os.listdir(os.path.dirname(DATA_FILE)):
        p = os.path.join(os.path.dirname(DATA_FILE), name)
        print(' -', name, os.path.getsize(p) if os.path.isfile(p) else '<dir>')

# If films.json still missing, create a debug file and write a small JSON
if not os.path.exists(DATA_FILE):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    debug_path = os.path.join(os.path.dirname(DATA_FILE), '._debug.txt')
    with open(debug_path, 'w', encoding='utf-8') as f:
        f.write('debug marker')
    print('Wrote debug marker at', debug_path)
else:
    # print last 5 entries from JSON
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        try:
            data = json.load(f)
            print('Entries in films.json:', len(data))
            print('Last IDs:', [d.get('id') for d in data[-5:]])
        except Exception as e:
            print('Failed reading JSON:', e)

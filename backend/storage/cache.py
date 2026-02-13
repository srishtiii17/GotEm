import json
import os


DB_FILE = "storage/data.json"


# Make sure DB exists
def init_db():

    os.makedirs("storage", exist_ok=True)

    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump({}, f)


# Load all data
def load_db():

    init_db()

    with open(DB_FILE, "r") as f:
        return json.load(f)


# Save all data
def write_db(data):

    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)


# Get record from cache
def get_record(hash_key):

    db = load_db()

    return db.get(hash_key)


# Save record to cache
def save_record(hash_key, result):

    db = load_db()

    db[hash_key] = result

    write_db(db)


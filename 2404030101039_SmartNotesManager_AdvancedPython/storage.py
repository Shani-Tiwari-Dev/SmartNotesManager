import json
from note import Note

FILE = "notes.json"

def load_notes():
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
            return [Note.from_dict(n) for n in data]
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error loading notes: {e}")
        return []

def save_notes(notes):
    try:
        with open(FILE, "w") as f:
            json.dump([n.to_dict() for n in notes], f, indent=4)
    except Exception as e:
        print(f"Error saving notes: {e}")
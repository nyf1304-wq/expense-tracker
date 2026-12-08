"""
Saving and loading data as a JSON file
"""

import json
import os

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_FOLDER, "data", "transactions.json")

def create_empty_data():
    """Return empty application state"""
    return {"transactions": []}

def load_data(path=DATA_FILE):
    """Load application state from a JSON file"""
    if not os.path.exists(path):
        print("  No saved data found. Starting with an empty list.")
        return create_empty_data()

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"  Warning: could not read {os.path.basename(path)} ({error}).")
        print("  Starting with an empty list.")
        return create_empty_data()

    print(f"  Loaded {len(data['transactions'])} transaction(s) "
          f"from {os.path.basename(path)}.")
    return data

def save_data(data, path=DATA_FILE):
    """Save application state to JSON file"""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
    except OSError as error:
        print(f"  Error: could not save data ({error}).")
        return False

    print(f"  Saved {len(data['transactions'])} transaction(s) "
          f"to {os.path.basename(path)}.")
    return True
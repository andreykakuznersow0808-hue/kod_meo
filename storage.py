import json

def save_data(accounts, filename="data.json"):
    with open(filename, 'w') as f:
        json.dump([acc.to_dict() for acc in accounts], f, indent=4)

def load_data(filename="data.json"):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
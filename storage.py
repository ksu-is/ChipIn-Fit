import json
import os

DATA_FILE = "checkins.json"


def load_checkins():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_checkin(entry):
    history = load_checkins()
    history.append(entry)
    with open(DATA_FILE, "w") as file:
        json.dump(history, file, indent=4)
    print("\nCheck-in saved to history!")


def display_history():
    history = load_checkins()
    if not history:
        print("\nNo check-ins recorded yet. Complete Option 1 first!")
        return

    print("\n--- Check-In History ---")
    for i, item in enumerate(history, start=1):
        print(
            f"{i}. [{item['date']}] Energy: {item['energy']}/10 | "
            f"Stress: {item['stress']}/10 | Time: {item['minutes']} mins"
        )
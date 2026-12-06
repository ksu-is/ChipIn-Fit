import json
import os

DATA_FILE = "checkins.json"


def load_checkins():
         if not os.path.exists(DATA_FILE):
             return []
         try:
             with open(DATA_FILE, "r") as file:
                 return json.load(file)
         except json.JSONDecodeError:
             return []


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

def display_stats():
         history = load_checkins()
         if not history:
             print("\nNo check-ins recorded yet. Complete Option 1 first!")
             return

         total = len(history)
         avg_energy = sum(item["energy"] for item in history) / total
         avg_stress = sum(item["stress"] for item in history) / total
         total_mins = sum(item["minutes"] for item in history)

         print("\n--- Wellness Stats ---")
         print(f"Total Check-Ins: {total}")
         print(f"Average Energy:  {avg_energy:.1f}/10")
         print(f"Average Stress:  {avg_stress:.1f}/10")
         print(f"Total Workout Time Logged: {total_mins} mins")
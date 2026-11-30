from datetime import datetime


def get_valid_number(prompt, min_val, max_val):
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def run_checkin():
    print("\n--- Daily Check-In ---")
    energy = get_valid_number("Energy level (1-10): ", 1, 10)
    stress = get_valid_number("Stress level (1-10): ", 1, 10)
    minutes = get_valid_number("Available workout time in minutes (5-120): ", 5, 120)

    entry = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "energy": energy,
        "stress": stress,
        "minutes": minutes,
    }

    print("\nCheck-in recorded!")
    print(f"Energy: {energy}/10 | Stress: {stress}/10 | Time: {minutes} mins")
    return entry
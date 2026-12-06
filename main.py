import sys
from checkin import run_checkin
from recommendations import (
    get_workout_recommendation,
    get_meal_recommendation,
    get_motivation_tip,
)
from storage import save_checkin, display_history, display_stats


def display_menu():
    print("\n" + "=" * 30)
    print("         CHIPIN FIT")
    print("=" * 30)
    print("1. Start Daily Check-In")
    print("2. View Check-In History")
    print("3. View Wellness Stats")
    print("4. Exit")
    print("=" * 30)


def get_menu_choice():
    while True:
        choice = input("Select an option (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            return choice
        print("Invalid input. Please enter 1, 2, 3, or 4.")


def main():
    print("Welcome to ChipIn Fit - Chipping in for your own health every day.")
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "1":
            entry = run_checkin()
            workout = get_workout_recommendation(entry["energy"], entry["minutes"])
            print(f"\nRecommended Workout:\n{workout}")
            meal = get_meal_recommendation(entry["energy"], entry["stress"])
            tip = get_motivation_tip(entry["stress"])
            print(f"\nBudget Meal Idea:\n{meal}")
            print(f"\nDaily Mindset Tip:\n{tip}")
            save_checkin(entry)
        elif choice == "2":
            print("\n[History viewer coming next...]")
            display_history()
        elif choice == "3":
            display_stats()
        elif choice == "4":
            print("\nGreat work showing up today. See you tomorrow!")
            sys.exit(0)


if __name__ == "__main__":
    main()
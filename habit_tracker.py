
import json
from datetime import date, timedelta
from pathlib import Path

FILE_NAME = Path(__file__).with_name("habits.json")


def load_habits():
    if FILE_NAME.exists():
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved habits. Starting with an empty list.")
    return []


def save_habits(habits):
    with open(FILE_NAME, "w") as file:
        json.dump(habits, file, indent=4)


def add_habit(habits):
    name = input("Enter habit name: ").strip()

    if not name:
        print("Habit name cannot be empty.")
        return

    habit = {
        "name": name,
        "completed_dates": []
    }

    habits.append(habit)
    save_habits(habits)
    print(f"Success! '{name}' has been added.")


def view_habits(habits):
    print("\n========== YOUR HABITS ==========")

    if not habits:
        print("No habits found. Please add a habit first.")
        return

    for number, habit in enumerate(habits, start=1):
        completed = date.today().isoformat() in habit["completed_dates"]
        status = "Completed today" if completed else "Not completed today"

        print(f"{number}. {habit['name']}")
        print(f"   Status: {status}")
        print(f"   Total completions: {len(habit['completed_dates'])}")

    print("=================================")


def mark_complete(habits):
    if not habits:
        print("No habits available. Add a habit first.")
        return

    view_habits(habits)

    try:
        number = int(input("Enter habit number to complete: "))
        if number < 1 or number > len(habits):
            print("Invalid habit number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    habit = habits[number - 1]
    today = date.today().isoformat()

    if today in habit["completed_dates"]:
        print("This habit is already completed today!")
    else:
        habit["completed_dates"].append(today)
        save_habits(habits)
        print(f"Great job! '{habit['name']}' marked as completed.")


def update_habit(habits):
    if not habits:
        print("No habits available to update.")
        return

    view_habits(habits)

    try:
        number = int(input("Enter habit number to update: "))
        if number < 1 or number > len(habits):
            print("Invalid habit number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    new_name = input("Enter the new habit name: ").strip()

    if new_name:
        habits[number - 1]["name"] = new_name
        save_habits(habits)
        print("Habit updated successfully!")
    else:
        print("Habit name cannot be empty.")


def delete_habit(habits):
    if not habits:
        print("No habits available to delete.")
        return

    view_habits(habits)

    try:
        number = int(input("Enter habit number to delete: "))
        if number < 1 or number > len(habits):
            print("Invalid habit number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    removed = habits.pop(number - 1)
    save_habits(habits)
    print(f"'{removed['name']}' deleted successfully.")


def weekly_statistics(habits):
    if not habits:
        print("No habits available. Add a habit first.")
        return

    today = date.today()
    week_start = today - timedelta(days=today.weekday())

    print("\n========== WEEKLY STATISTICS ==========")

    for habit in habits:
        count = 0

        for completed_date in habit["completed_dates"]:
            try:
                completed = date.fromisoformat(completed_date)
                if week_start <= completed <= today:
                    count += 1
            except ValueError:
                continue

        print(f"{habit['name']}: {count} completion(s) this week")

    print("=======================================")


def main():
    habits = load_habits()

    while True:
        print("\n")
        print("================================")
        print("       PYTHON HABIT TRACKER")
        print("================================")
        print("1. Add Habit")
        print("2. View Habits")
        print("3. Mark Habit Complete")
        print("4. Update Habit")
        print("5. Delete Habit")
        print("6. Weekly Statistics")
        print("7. Exit")
        print("================================")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_habit(habits)
        elif choice == "2":
            view_habits(habits)
        elif choice == "3":
            mark_complete(habits)
        elif choice == "4":
            update_habit(habits)
        elif choice == "5":
            delete_habit(habits)
        elif choice == "6":
            weekly_statistics(habits)
        elif choice == "7":
            print("Thank you for using Python Habit Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()

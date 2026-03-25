import matplotlib.pyplot as plt
import json
from datetime import datetime

habits = {}

def save_data(filename="habits.json"):
    with open(filename, "w") as f:
        json.dump(habits, f, indent=4)
    print("💾 Data saved successfully!")

def load_data(filename="habits.json"):
    global habits
    try:
        with open(filename, "r") as f:
            habits = json.load(f)
        print("📂 Data loaded successfully!")
    except FileNotFoundError:
        habits = {}
        print("⚠️ No saved data found, starting fresh.")

def add_habit(habit):
    habit = habit.strip().capitalize()
    if habit == "":
        print("⚠️ Habit name cannot be empty")
        return
    if habit not in habits:
        habits[habit] = []
        print(f"✅ Habit '{habit}' added successfully")
    else:
        print("❌ Habit already exists")

def mark_habit(habit, status):
    habit = habit.strip().capitalize()
    if habit in habits:
        today = datetime.now().strftime("%Y-%m-%d")  # store date
        habits[habit].append({"date": today, "status": status})
        print(f"📌 Habit '{habit}' updated for {today}")
    else:
        print("❌ Habit not found")

def delete_habit(habit):
    habit = habit.strip().capitalize()
    if habit in habits:
        del habits[habit]
        print(f"🗑️ Habit '{habit}' deleted successfully")
    else:
        print("❌ Habit not found")

def show_list():
    if not habits:
        print("⚠️ No habits yet")
        return
    print("\n📋 Habit Summary:")
    for habit, records in habits.items():
        completed = sum(1 for r in records if r["status"] == 1)
        not_completed = sum(1 for r in records if r["status"] == 0)
        print(f"- {habit}: ✅ {completed} | ❌ {not_completed}")

def show_analytics():
    if not habits:
        print("⚠️ No data to display")
        return
    names = list(habits.keys())
    completed = [sum(1 for r in records if r["status"] == 1) for records in habits.values()]
    not_completed = [sum(1 for r in records if r["status"] == 0) for records in habits.values()]

    plt.figure(figsize=(8, 5))
    plt.bar(names, completed, color="#4CAF50", label="✅ Completed (Green)")
    plt.bar(names, not_completed, bottom=completed, color="#FF5722", label="❌ Not Completed (Orange)")
    plt.xlabel("Habits")
    plt.ylabel("Days")
    plt.title("Habit Tracker Progress")
    plt.legend(loc="upper right")
    plt.show()

def menu():
    load_data()  # load saved data at start
    while True:
        print("\n=== 📅 Habit Tracker Menu ===")
        print("1. Add Habit")
        print("2. Mark Habit Completed")
        print("3. Mark Habit Not Completed")
        print("4. Show Habit List")
        print("5. Show Progress Chart")
        print("6. Save Data")
        print("7. Delete Habit")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            habit = input("Enter habit name: ")
            add_habit(habit)
        elif choice == "2":
            habit = input("Enter habit name: ")
            mark_habit(habit, 1)
            save_data()  # auto-save after marking
        elif choice == "3":
            habit = input("Enter habit name: ")
            mark_habit(habit, 0)
        elif choice == "4":
            show_list()
        elif choice == "5":
            show_analytics()
        elif choice == "6":
            save_data()
        elif choice == "7":
            habit = input("Enter habit name to delete: ")
            delete_habit(habit)
        elif choice == "8":
            save_data()  # auto-save before exit
            print("👋 Exiting Habit Tracker. Stay consistent!")
            break
        else:
            print("⚠️ Invalid choice, please try again.")

# Run the menu
menu() # Start the habit tracker application

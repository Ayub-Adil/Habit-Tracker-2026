import matplotlib.pyplot as plt   # For plotting graphs
import json                      # For saving/loading data in JSON format
from datetime import datetime   # To get current date

habits = {}  # Dictionary to store habits and their records

# Function to save habit data into a JSON file
def save_data(filename="habits.json"):
    with open(filename, "w") as f:
        json.dump(habits, f, indent=4)  # Convert dictionary to JSON
    print("💾 Data saved successfully!")

# Function to load habit data from JSON file
def load_data(filename="habits.json"):
    global habits
    try:
        with open(filename, "r") as f:
            habits = json.load(f)  # Load JSON into dictionary
        print("📂 Data loaded successfully!")
    except FileNotFoundError:
        habits = {}  # If file not found, initialize empty dictionary
        print("⚠️ No saved data found, starting fresh.")

# Function to add a new habit
def add_habit(habit):
    habit = habit.strip().capitalize()  # Clean and format input
    if habit == "":
        print("⚠️ Habit name cannot be empty")
        return
    if habit not in habits:
        habits[habit] = []  # Initialize empty list for records
        print(f"✅ Habit '{habit}' added successfully")
    else:
        print("❌ Habit already exists")

# Function to mark a habit (completed or not)
def mark_habit(habit, status):
    habit = habit.strip().capitalize()
    if habit in habits:
        today = datetime.now().strftime("%Y-%m-%d")  # Get today's date
        habits[habit].append({"date": today, "status": status})  # Add record
        print(f"📌 Habit '{habit}' updated for {today}")
    else:
        print("❌ Habit not found")

# Function to delete a habit
def delete_habit(habit):
    habit = habit.strip().capitalize()
    if habit in habits:
        del habits[habit]  # Remove habit from dictionary
        print(f"🗑️ Habit '{habit}' deleted successfully")
    else:
        print("❌ Habit not found")

# Function to display all habits with summary
def show_list():
    if not habits:
        print("⚠️ No habits yet")
        return
    print("\n📋 Habit Summary:")
    for habit, records in habits.items():
        # Count completed and not completed days
        completed = sum(1 for r in records if r["status"] == 1)
        not_completed = sum(1 for r in records if r["status"] == 0)
        print(f"- {habit}: ✅ {completed} | ❌ {not_completed}")

# Function to display graphical analytics
def show_analytics():
    if not habits:
        print("⚠️ No data to display")
        return

    names = list(habits.keys())  # Habit names

    # Count completed and not completed days for each habit
    completed = [sum(1 for r in records if r["status"] == 1) for records in habits.values()]
    not_completed = [sum(1 for r in records if r["status"] == 0) for records in habits.values()]

    # Create bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(names, completed, color="#4CAF50", label="✅ Completed (Green)")
    plt.bar(names, not_completed, bottom=completed, color="#FF5722", label="❌ Not Completed (Orange)")
    
    plt.xlabel("Habits")
    plt.ylabel("Days")
    plt.title("Habit Tracker Progress")
    plt.legend(loc="upper right")
    plt.show()

# Main menu function (user interface)
def menu():
    load_data()  # Load saved data at program start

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

        # Perform action based on user choice
        if choice == "1":
            habit = input("Enter habit name: ")
            add_habit(habit)

        elif choice == "2":
            habit = input("Enter habit name: ")
            mark_habit(habit, 1)  # 1 = Completed
            save_data()  # Auto-save after marking

        elif choice == "3":
            habit = input("Enter habit name: ")
            mark_habit(habit, 0)  # 0 = Not completed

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
            save_data()  # Save before exiting
            print("👋 Exiting Habit Tracker. Stay consistent!")
            break

        else:
            print("⚠️ Invalid choice, please try again.")

# Start the program
menu()

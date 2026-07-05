from datetime import date, timedelta

# ---------- Data Functions ----------

def load_habits():
    habits = []
    try:
        with open("habits.csv", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 1 and parts[0] != "":
                    habits.append(parts[0])
    except:
        pass
    return habits

def save_habits(habits):
    existing_dates = load_dates()
    with open("habits.csv", "w") as f:
        for habit in habits:
            f.write(habit + "\n")
        for name, date_list in existing_dates.items():
            for d in date_list:
                f.write(name + "," + d + "\n")

def load_dates():
    dates = {}
    try:
        with open("habits.csv", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) > 1:
                    name = parts[0]
                    date_val = parts[1]
                    if name not in dates:
                        dates[name] = []
                    dates[name].append(date_val)
    except:
        pass
    return dates

# ---------- Features ----------

def add_habit():
    habits = load_habits()
    name = input("Enter habit name: ").strip().lower()
    if not name:
        print("Name can't be empty!")
        return
    if name in habits:
        print(f"'{name}' already exists!")
    else:
        habits.append(name)
        save_habits(habits)
        print(f"✅ '{name}' added!")

def mark_done():
    habits = load_habits()
    if not habits:
        print("No habits yet! Add one first.")
        return
    print("Your habits:", habits)
    name = input("Which habit did you complete today? =  ").strip().lower()
    if name not in habits:
        print("Habit not found!")
    else:
        today = str(date.today())
        dates = load_dates()
        if name in dates and today in dates[name]:
            print(f"'{name}' already marked for today!")
        else:
            with open("habits.csv", "a") as f:
                f.write(name + "," + today + "\n")
            print(f"✅ '{name}' marked done for today!")

def view_streaks():
    dates = load_dates()
    if not dates:
        print("No habits marked done yet!")
        return
    print("\n🔥 Streak Report:")
    print(f"{'Habit':<20} {'Days Completed':<15} {'Current Streak'}")
    print("-" * 50)
    for name, date_list in dates.items():
        streak = get_streak(date_list)
        print(f"{name:<20} {len(date_list):<15} {streak} day(s)")

def get_streak(date_list):
    if not date_list:
        return 0
    sorted_dates = sorted(date_list)
    last = date.fromisoformat(sorted_dates[-1])
    today = date.today()
    if (today - last).days > 1:
        return 0
    streak = 1
    for i in range(len(sorted_dates) - 1, 0, -1):
        d1 = date.fromisoformat(sorted_dates[i])
        d2 = date.fromisoformat(sorted_dates[i - 1])
        if (d1 - d2).days == 1:
            streak += 1
        else:
            break
    return streak

def weekly_summary():
    dates = load_dates()
    if not dates:
        print("No habits marked done yet!")
        return
    today = date.today()
    week = [str(today - timedelta(days=i)) for i in range(6, -1, -1)]
    print("\n Last 7 Days:")
    print(f"{'Habit':<15}", end="")
    for d in week:
        print(f" {d[5:]}", end="")
    print()
    print("-" * 60)
    for name, date_list in dates.items():
        print(f"{name:<15}", end="")
        for d in week:
            print("  ✅ " if d in date_list else "  ❌ ", end="")
        print()

# ---------- Main Menu ----------

print("=" * 40)
print("   🌟 Welcome to Habit Tracker 🌟")
print("=" * 40)

while True:
    print("\n--- Menu ---")
    print("1. Add habit")
    print("2. Mark habit as done today")
    print("3. View streaks")
    print("4. Weekly summary")
    print("5. Exit")

    choice = input("\nChoose (1-5): ").strip()

    if choice == "1":
        add_habit()
        input("Press Enter to continue...")
    elif choice == "2":
        mark_done()
        input("Press Enter to continue...")
    elif choice == "3":
        view_streaks()
        input("Press Enter to continue...")
    elif choice == "4":
        weekly_summary()
        input("Press Enter to continue...")
    elif choice == "5":
        print("👋 Goodbye! Keep up your habits!")
        break
    else:
        print("Invalid choice! Enter 1-5.")
        input("Press Enter to continue...")
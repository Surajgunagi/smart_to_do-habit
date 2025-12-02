# Simple Smart To-Do & Habit Companion
# No classes – only lists, dictionaries, and simple logic

tasks = []            # each task: {"title": "Buy milk", "done_day": 2}
habits = {}           # each habit: {"streak": x, "last_done_day": y}
current_day = 1       # day counter


# ---------------- TASK FUNCTIONS ------------------
def add_task():
    title = input("Enter task: ")
    tasks.append({"title": title, "done_day": None})
    print("Task added!")

def list_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    print("\nTasks:")
    for i, t in enumerate(tasks, start=1):
        if t["done_day"] == current_day:
            status = "✔ Done today"
        else:
            status = "✖ Pending"
        print(f"{i}. {t['title']} — {status}")
    print()

def mark_task_done():
    list_tasks()
    try:
        num = int(input("Enter task number to mark done: "))
        tasks[num-1]["done_day"] = current_day
        print("Task marked done!")
    except:
        print("Invalid number.")


# ---------------- HABIT FUNCTIONS ------------------
def add_habit():
    name = input("Enter habit name: ").lower()
    if name in habits:
        print("Habit already exists.")
        return
    habits[name] = {"streak": 0, "last_done_day": None}
    print("Habit added!")

def list_habits():
    if not habits:
        print("No habits yet.")
        return
    print("\nHabits:")
    for name, h in habits.items():
        if h["last_done_day"] == current_day:
            today = "✔ Done today"
        else:
            today = "✖ Not done today"
        print(f"- {name} — streak: {h['streak']} — {today}")
    print()

def mark_habit_done():
    list_habits()
    name = input("Enter habit name to mark done: ").lower()
    if name not in habits:
        print("Habit does not exist.")
        return

    h = habits[name]

    # streak logic
    if h["last_done_day"] == current_day:
        print("Already marked done today.")
        return
    elif h["last_done_day"] == current_day - 1:
        h["streak"] += 1
    else:
        h["streak"] = 1

    h["last_done_day"] = current_day
    print("Habit marked done!")


# ------------ WELLNESS INSIGHT ----------------
def wellness_insight():
    # Task score
    if tasks:
        done_today = sum(1 for t in tasks if t["done_day"] == current_day)
        task_score = done_today / len(tasks)
    else:
        task_score = 0.5  # neutral if no tasks

    # Habit score
    if habits:
        streak_values = []
        for h in habits.values():
            # normalize streak from 0..7
            streak_values.append(min(h["streak"], 7) / 7)
        habit_score = sum(streak_values) / len(streak_values)
    else:
        habit_score = 0.5

    # final score
    score = int((task_score * 0.6 + habit_score * 0.4) * 100)

    print("\n--- Wellness Insight ---")
    print(f"Tasks completed today: {done_today}/{len(tasks) if tasks else 0}")
    print(f"Task score: {task_score:.2f}")
    print(f"Habit score: {habit_score:.2f}")
    print(f"Overall wellness: {score}%")

    if score >= 85:
        print("🔥 Excellent! You're very consistent!")
    elif score >= 60:
        print("🙂 Good job, keep improving.")
    elif score >= 40:
        print("😐 Average—focus on key habits/tasks.")
    else:
        print("😔 Tough day, try smaller goals tomorrow.")
    print("------------------------\n")


# ------------ ADVANCE DAY -----------------------
def advance_day():
    global current_day
    current_day += 1
    print(f"Moved to the next day! Now it's Day {current_day}.\n")


# ---------------- MAIN MENU LOOP ------------------
while True:
    print(f"\n=== Day {current_day} ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Mark Task Done")
    print("4. Add Habit")
    print("5. List Habits")
    print("6. Mark Habit Done")
    print("7. Show Wellness Insight")
    print("8. Next Day")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1": add_task()
    elif choice == "2": list_tasks()
    elif choice == "3": mark_task_done()
    elif choice == "4": add_habit()
    elif choice == "5": list_habits()
    elif choice == "6": mark_habit_done()
    elif choice == "7": wellness_insight()
    elif choice == "8": advance_day()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")

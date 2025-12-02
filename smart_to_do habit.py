"""
Smart To-Do & Habit Companion
"""

from typing import List, Dict

class Task:
    _id_counter = 1

    def __init__(self, title: str, notes: str = ""):
        self.id = Task._id_counter
        Task._id_counter += 1
        self.title = title
        self.notes = notes
        self.done_on_day = None  # store day number when marked done

    def mark_done(self, day: int):
        self.done_on_day = day

    def is_done_today(self, current_day: int) -> bool:
        return self.done_on_day == current_day

    def __str__(self):
        return f"[{self.id}] {self.title}" + (f" — {self.notes}" if self.notes else "")

class Habit:
    def __init__(self, name: str):
        self.name = name
        self.current_streak = 0
        self.last_done_day = None  # the last day number when habit was marked done

    def mark_done(self, day: int):
        if self.last_done_day == day:
            # already marked today
            return
        if self.last_done_day == day - 1:
            # continuing streak
            self.current_streak += 1
        else:
            # break then start again
            self.current_streak = 1
        self.last_done_day = day

    def did_today(self, day: int) -> bool:
        return self.last_done_day == day

    def __str__(self):
        return f"{self.name} (streak: {self.current_streak})"

class SmartCompanion:
    def __init__(self):
        self.tasks: List[Task] = []
        self.habits: Dict[str, Habit] = {}
        self.current_day = 1  # simulate days as integer counter; start from day 1

    # ----------------- Task methods -----------------
    def add_task(self, title: str, notes: str = ""):
        t = Task(title.strip(), notes.strip())
        self.tasks.append(t)
        print(f"Task added: {t}")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks added yet.")
            return
        print(f"Tasks for day {self.current_day}:")
        for t in self.tasks:
            status = "✔ Done today" if t.is_done_today(self.current_day) else "⏳ Pending"
            print(f"  {t.id}. {t.title} — {status}")

    def mark_task_done(self, task_id: int):
        for t in self.tasks:
            if t.id == task_id:
                if t.is_done_today(self.current_day):
                    print("That task is already marked done today.")
                else:
                    t.mark_done(self.current_day)
                    print(f"Marked done: {t.title}")
                return
        print("Task ID not found.")

    # ----------------- Habit methods -----------------
    def add_habit(self, name: str):
        key = name.strip().lower()
        if key in self.habits:
            print("Habit already exists.")
            return
        self.habits[key] = Habit(name.strip())
        print(f"Habit added: {name.strip()}")

    def list_habits(self):
        if not self.habits:
            print("No habits added yet.")
            return
        print(f"Habits on day {self.current_day}:")
        for h in self.habits.values():
            today = "✔ Done today" if h.did_today(self.current_day) else "✖ Not done today"
            print(f"  - {h.name}: streak {h.current_streak} — {today}")

    def mark_habit_done(self, name: str):
        key = name.strip().lower()
        if key not in self.habits:
            print("Habit not found. Add it first.")
            return
        habit = self.habits[key]
        if habit.did_today(self.current_day):
            print("Habit already marked done today.")
            return
        habit.mark_done(self.current_day)
        print(f"Marked habit done: {habit.name} (streak now {habit.current_streak})")

    # ----------------- Day / Wellness logic -----------------
    def advance_day(self, days: int = 1):
        if days < 1:
            print("Advance by at least 1 day.")
            return
        self.current_day += days
        print(f"Advanced time — current day is now {self.current_day}.")
        # tasks are daily items; not automatically removed; their done_on_day relates to day marking.

    def daily_wellness_insight(self):
        # Tasks score: proportion of tasks done today (if no tasks, count as neutral 0.5)
        total_tasks = len(self.tasks)
        if total_tasks == 0:
            tasks_score = 0.5
        else:
            done_today = sum(1 for t in self.tasks if t.is_done_today(self.current_day))
            tasks_score = done_today / total_tasks  # 0..1

        # Habits score: average of normalized streaks (normalize by 7 days cap)
        if not self.habits:
            habits_score = 0.5
        else:
            normalized = []
            for h in self.habits.values():
                # reward streaks up to 7 days; long streaks still good but capped for balance
                norm = min(h.current_streak, 7) / 7.0
                normalized.append(norm)
            habits_score = sum(normalized) / len(normalized)  # 0..1

        # Weighted combination
        wellness = tasks_score * 0.6 + habits_score * 0.4  # 0..1
        percent = int(round(wellness * 100))

        # Friendly insight
        if percent >= 85:
            msg = "Fantastic — you're on a great streak! Keep up the excellent balance of tasks and habits."
        elif percent >= 65:
            msg = "Good job — you're doing well. A little more consistency will make it great."
        elif percent >= 40:
            msg = "Fair — some progress, but try focusing on high-impact tasks or maintaining habit streaks."
        else:
            msg = "Tough day — consider simplifying today's tasks and focusing on one habit to rebuild momentum."

        # Compose break down summary
        print("\n--- Daily Wellness Insight ---")
        print(f"Day: {self.current_day}")
        print(f"Tasks done today: {sum(1 for t in self.tasks if t.is_done_today(self.current_day))}/{total_tasks}")
        print(f"Avg. habit streak (normalized): {habits_score:.2f} (0..1 scale)")
        print(f"Overall wellness score: {percent}%")
        print(msg)
        print("------------------------------\n")

    # ----------------- UI Loop -----------------
    def run(self):
        print("Welcome to Smart To-Do & Habit Companion (console edition)")
        print("Type the number for an action. (Data is in-memory only for this session.)\n")

        while True:
            print(f"=== Day {self.current_day} ===")
            print("1) Tasks menu")
            print("2) Habits menu")
            print("3) Show daily wellness insight")
            print("4) Advance day (simulate next day)")
            print("5) Quick demo (adds sample items)")
            print("0) Exit")
            choice = input("Choose: ").strip()

            if choice == "1":
                self.tasks_menu()
            elif choice == "2":
                self.habits_menu()
            elif choice == "3":
                self.daily_wellness_insight()
            elif choice == "4":
                try:
                    d = input("Advance how many days? (default 1): ").strip()
                    days = int(d) if d else 1
                except ValueError:
                    print("Please provide a valid integer.")
                    continue
                self.advance_day(days)
            elif choice == "5":
                self.demo_setup()
            elif choice == "0":
                print("Goodbye — stay well!")
                break
            else:
                print("Unknown choice. Try again.")

    # ----------------- Submenus -----------------
    def tasks_menu(self):
        while True:
            print("\n-- Tasks Menu --")
            print("1) Add task")
            print("2) List tasks")
            print("3) Mark task done")
            print("4) Back")
            c = input("Choice: ").strip()
            if c == "1":
                title = input("Task title: ").strip()
                if not title:
                    print("Title cannot be empty.")
                    continue
                notes = input("Optional notes: ").strip()
                self.add_task(title, notes)
            elif c == "2":
                self.list_tasks()
            elif c == "3":
                try:
                    tid = int(input("Task ID to mark done: ").strip())
                except ValueError:
                    print("Enter a numeric Task ID.")
                    continue
                self.mark_task_done(tid)
            elif c == "4":
                break
            else:
                print("Try again.")

    def habits_menu(self):
        while True:
            print("\n-- Habits Menu --")
            print("1) Add habit")
            print("2) List habits")
            print("3) Mark habit done for today")
            print("4) Back")
            c = input("Choice: ").strip()
            if c == "1":
                name = input("Habit name (e.g., Drink water): ").strip()
                if not name:
                    print("Name cannot be empty.")
                    continue
                self.add_habit(name)
            elif c == "2":
                self.list_habits()
            elif c == "3":
                name = input("Which habit did you do today? (type name): ").strip()
                if not name:
                    print("Please type the habit name.")
                    continue
                self.mark_habit_done(name)
            elif c == "4":
                break
            else:
                print("Try again.")

    # ----------------- Demo helpers -----------------
    def demo_setup(self):
        # Adds a couple of sample tasks and habits to show app behavior
        if not self.tasks and not self.habits:
            self.add_task("Finish project report", "Draft and proofread")
            self.add_task("Email team updates")
            self.add_habit("Drink water")
            self.add_habit("Exercise")
            print("Sample tasks & habits added. Mark some done and view the wellness insight.")
        else:
            print("Demo cannot run — app already has items.")

# Entry point
if __name__ == "__main__":
    app = SmartCompanion()
    app.run()

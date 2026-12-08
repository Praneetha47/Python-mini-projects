import json
import os

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

if __name__ == "__main__":
    tasks = load_tasks()
    while True:
        print("\n1. View Tasks  2. Add Task  3. Remove Task  4. Exit")
        cmd = input("Select: ").strip()
        if cmd == "1":
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
        elif cmd == "2":
            tasks.append(input("Task description: "))
            save_tasks(tasks)
        elif cmd == "3":
            idx = int(input("Task number to remove: ")) - 1
            if 0 <= idx < len(tasks):
                tasks.pop(idx)
                save_tasks(tasks)
        elif cmd == "4":
            break

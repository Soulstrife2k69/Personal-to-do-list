import json
import os

# --------------------------
# Task Class
# --------------------------
class Task:
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def __repr__(self):
        status = "✅ Completed" if self.completed else "❌ Pending"
        return f"[{status}] {self.title} ({self.category}) - {self.description}"


# --------------------------
# File Handling
# --------------------------
def save_tasks(tasks):
    with open('tasks.json', 'w') as f:
        json.dump([task.__dict__ for task in tasks], f, indent=4)


def load_tasks():
    if not os.path.exists('tasks.json'):
        return []
    with open('tasks.json', 'r') as f:
        return [Task(**data) for data in json.load(f)]


# --------------------------
# Core Features
# --------------------------
def add_task(tasks):
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    category = input("Enter category (Work/Personal/Urgent): ")
    task = Task(title, description, category)
    tasks.append(task)
    print("✅ Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found!")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


def mark_task_completed(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to mark completed: ")) - 1
        tasks[index].mark_completed()
        print("✅ Task marked as completed!")
    except (IndexError, ValueError):
        print("❌ Invalid task number!")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to delete: ")) - 1
        deleted = tasks.pop(index)
        print(f"✅ Deleted task: {deleted.title}")
    except (IndexError, ValueError):
        print("❌ Invalid task number!")


# --------------------------
# Main Application Loop
# --------------------------
def main():
    tasks = load_tasks()
    while True:
        print("\n====== Personal To-Do List ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_task_completed(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("✅ Tasks saved. Exiting the app.")
            break
        else:
            print("❌ Invalid choice. Try again!")


if __name__ == "__main__":
    main()

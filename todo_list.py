# ============================================
# Synent Technologies - Python Internship
# Task 3: To-Do List (CLI)
# Developer: Lincoln Adura
# ============================================

tasks = []

def add_task():
    task = input("\nEnter the task you want to add: ").strip()
    if task:
        tasks.append(task)
        print(f"✅ Task '{task}' added successfully!")
    else:
        print("❌ Task cannot be empty!")

def delete_task():
    if not tasks:
        print("\n❌ No tasks to delete!")
        return
    view_tasks()
    try:
        task_num = int(input("\nEnter task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"✅ Task '{removed}' deleted successfully!")
        else:
            print("❌ Invalid task number!")
    except ValueError:
        print("❌ Please enter a valid number!")

def view_tasks():
    print("\n" + "=" * 40)
    print("           YOUR TO-DO LIST")
    print("=" * 40)
    if not tasks:
        print("No tasks yet! Add some tasks.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task}")
    print("=" * 40)

def todo_list():
    print("=" * 40)
    print("  Synent Technologies - To-Do List")
    print("=" * 40)

    while True:
        print("\nWhat would you like to do?")
        print("  1. Add a task")
        print("  2. Delete a task")
        print("  3. View all tasks")
        print("  4. Exit")
        print("-" * 40)

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            delete_task()
        elif choice == "3":
            view_tasks()
        elif choice == "4":
            print("\nGoodbye! Stay productive! 👋")
            break
        else:
            print("❌ Invalid choice! Please select 1-4.")

if __name__ == "__main__":
    todo_list()
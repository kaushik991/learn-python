def add_task():
    task = input("📝 Enter a new task: ")
    with open("todo.txt", "a", encoding="utf-8") as f:
        f.write("[ ] " + task + "\n")
    print("✅ Task added successfully.")

def view_tasks():
    print("\n📋 --- To-Do List ---")
    try:
        with open("todo.txt", "r", encoding="utf-8") as f:
            tasks = f.readlines()
            if not tasks:
                print("No tasks found.")
            else:
                for idx, task in enumerate(tasks, 1):
                    print(f"{idx}. {task.strip()}")
    except FileNotFoundError:
        print("🚫 No to-do list found. Please add some tasks first.")

def mark_done():
    try:
        with open("todo.txt", "r", encoding="utf-8") as f:
            tasks = f.readlines()

        if not tasks:
            print("📭 No tasks to mark as done.")
            return

        view_tasks()
        choice = int(input("🔢 Enter the task number to mark as done: "))
        if 1 <= choice <= len(tasks):
            if "[✓]" in tasks[choice - 1]:
                print("⚠️ Task is already marked as done.")
            else:
                tasks[choice - 1] = tasks[choice - 1].replace("[ ]", "[✓]")
                with open("todo.txt", "w", encoding="utf-8") as f:
                    f.writelines(tasks)
                print("✅ Task marked as done.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")
    except FileNotFoundError:
        print("🚫 To-do file not found.")

def todo_menu():
    while True:
        print("\n📌 --- To-Do Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Exit")
        choice = input("🔎 Enter your choice: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            mark_done()
        elif choice == '4':
            print("👋 Exiting To-Do List.")
            break
        else:
            print("❗Invalid choice. Try again.")

# Start the app
todo_menu()

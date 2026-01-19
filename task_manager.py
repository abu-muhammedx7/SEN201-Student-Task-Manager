# Name: Abu Muhammed Awwal
# Matric Number: 24/15701
# Course: SEN 201
# Department: Computer Science
# Project Title: Student Task Manager

tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully.\n")

def view_tasks():
    if not tasks:
        print("No tasks available.\n")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['task']} - {status}")
    print()

def complete_task():
    view_tasks()
    if not tasks:
        return

    choice = int(input("Enter task number to mark as completed: "))
    if 1 <= choice <= len(tasks):
        tasks[choice - 1]["completed"] = True
        print("Task marked as completed.\n")
    else:
        print("Invalid choice.\n")

def main():
    while True:
        print("=== Student Task Manager ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Exit")

        option = input("Choose an option: ")

        if option == "1":
            add_task()
        elif option == "2":
            view_tasks()
        elif option == "3":
            complete_task()
        elif option == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid option. Try again.\n")

main()
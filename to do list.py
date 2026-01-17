# To-Do List App

def show_tasks():
    try:
        with open("task.txt", "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks found")
        else:
            print("Your tasks:")
            for task in tasks:
                print(task)

    except FileNotFoundError:
        print("No task found.")


def add_task():
    task = input("Enter a new task: ")
    with open("task.txt", "a") as file:
        file.writelines(task)
    print("Task added!")


def remove_task():
    try:
        with open("task.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("No tasks to remove.")
            return

        show_tasks()
        number = int(input("Enter the number of the task to remove: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number -1)

            with open("task.txt", "w") as file:
                file.writelines(tasks)

            print("Removed")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")



while True:
    print("=== TO-DO LIST ===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
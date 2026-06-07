def show_menu():
    """Display the main menu."""
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")


def add_task(tasks):
    """Add a task to the list."""
    task = input("Enter a task: ").strip()

    if not task:
        print("Task cannot be empty.")
        return

    tasks.append(task)
    print("Task added successfully!")


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def delete_task(tasks):
    """Delete a task from the list."""
    if not tasks:
        print("No tasks available to delete.")
        return

    view_tasks(tasks)

    try:
        number = int(input("Enter task number to delete: "))

        if number < 1 or number > len(tasks):
            print("Task does not exist.")
            return

        removed = tasks.pop(number - 1)
        print(f"Deleted: {removed}")

    except ValueError:
        print("Please enter a valid number.")


def main():
    """Main application loop."""
    tasks = []

    print("Welcome to the Python To-Do List App!")

    while True:
        show_menu()

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            delete_task(tasks)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid menu option.")

        print("-" * 30)


if __name__ == "__main__":
    main()
"""Entry point for the TaskFlow command-line application."""

from task_manager import TaskManager
from storage import JSONStorage
from utils import get_non_empty_input, get_task_id


def display_menu():
    """Display the available actions."""
    print("\n" + "=" * 42)
    print("           TASKFLOW - TO-DO MANAGER")
    print("=" * 42)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark a task as completed")
    print("4. Remove a task")
    print("5. Search tasks")
    print("6. View task statistics")
    print("7. Exit")
    print("=" * 42)


def main():
    """Load saved tasks and run the interactive menu."""
    storage = JSONStorage()
    manager = TaskManager(storage)
    print("Welcome to TaskFlow!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            title = get_non_empty_input("Task title: ")
            description = input("Description (optional): ").strip()
            task = manager.add_task(title, description)
            print(f"Task added successfully. ID: {task.task_id}")

        elif choice == "2":
            tasks = manager.get_all_tasks()
            if not tasks:
                print("No tasks found. Add your first task!")
            else:
                print("\nYOUR TASKS")
                for task in tasks:
                    status = "Completed" if task.completed else "Pending"
                    print(f"[{status}] ID: {task.task_id} | {task.title}")
                    if task.description:
                        print(f"    Description: {task.description}")
                    print(f"    Created: {task.created_at}")

        elif choice == "3":
            if not manager.get_all_tasks():
                print("There are no tasks to update.")
                continue
            task_id = get_task_id("Enter the task ID to complete: ")
            if manager.complete_task(task_id):
                print("Task marked as completed.")
            else:
                print(f"No task exists with ID {task_id}.")

        elif choice == "4":
            if not manager.get_all_tasks():
                print("There are no tasks to remove.")
                continue
            task_id = get_task_id("Enter the task ID to remove: ")
            if manager.remove_task(task_id):
                print("Task removed successfully.")
            else:
                print(f"No task exists with ID {task_id}.")

        elif choice == "5":
            keyword = get_non_empty_input("Enter a word to search for: ")
            matches = manager.search_tasks(keyword)
            if matches:
                print(f"\nFound {len(matches)} matching task(s):")
                for task in matches:
                    status = "Completed" if task.completed else "Pending"
                    print(f"[{status}] ID: {task.task_id} | {task.title}")
            else:
                print("No matching tasks found.")

        elif choice == "6":
            stats = manager.get_statistics()
            print("\nTASK STATISTICS")
            print(f"Total tasks:     {stats['total']}")
            print(f"Pending tasks:   {stats['pending']}")
            print(f"Completed tasks: {stats['completed']}")

        elif choice == "7":
            print("Your tasks have been saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nApplication closed. Goodbye!")

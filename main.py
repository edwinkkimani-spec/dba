from task_manager.validation import validate_task
from task_manager.task_utils import (
    add_task,
    mark_complete,
    view_pending,
    calculate_progress
)

from task_manager.validation import validate_task
tasks = []

while True:
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. Mark Task Complete")
    print("3. View Pending Tasks")
    print("4. Track Progress")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        mark_complete(tasks)

    elif choice == "3":
        view_pending(tasks)

    elif choice == "4":
     print(calculate_progress(tasks))

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
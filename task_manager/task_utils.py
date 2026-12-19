from .validation import validate_task
task = {
    "id": 1,
    "title": "Complete Python assignment",
    "description": "Finish the task management project",
    "completed": False
}

tasks = []

def add_task(tasks):
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()
    due_date = input("Enter due date: ").strip()

    try:
        validate_task(title, description, due_date)

        task = {
            "id": len(tasks) + 1,
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }

        tasks.append(task)

        print("Task added successfully!")

    except ValueError as error:
        print(error)


def mark_complete(tasks):
    task_id = int(input("Enter task ID: "))

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print("Task marked as complete!")
            return

    print("Task not found.")

def view_pending(tasks):
    for task in tasks:
        if task["completed"] == False:
            print(task["id"], task["title"])

def calculate_progress(tasks):
    if not tasks:
        return 0.0

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    progress = (completed_tasks / len(tasks)) * 100

    return progress
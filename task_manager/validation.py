def validate_title(title):
    if not title:
        raise ValueError("Task title cannot be empty.")

    if len(title) < 3:
        raise ValueError("Task title must be at least 3 characters long.")

    return True
def validate_task(title, description, due_date):
    if not title:
        raise ValueError("Title cannot be empty.")

    if len(title) < 3:
        raise ValueError("Title must be at least 3 characters.")

    if not description:
        raise ValueError("Description cannot be empty.")

    if len(description) < 3:
        raise ValueError("Description must be at least 3 characters.")

    if not due_date:
        raise ValueError("Due date cannot be empty.")

    return True
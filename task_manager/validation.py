def validate_title(title):
    if not title:
        raise ValueError("Task title cannot be empty.")

    if len(title) < 3:
        raise ValueError("Task title must be at least 3 characters long.")

    return True
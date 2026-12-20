def validate_title(title):
    if not title:
        raise ValueError("Task title cannot be empty.")

    if len(title) < 3:
        raise ValueError("Task title must be at least 3 characters long.")

    return True


def validate_description(description):
    if not description:
        raise ValueError("Task description cannot be empty.")

    if len(description) < 5:
        raise ValueError("Task description must be at least 5 characters long.")

    if len(description) > 500:
        raise ValueError("Task description cannot exceed 500 characters.")

    return True


def validate_task(title, description, due_date):
    validate_title(title)
    validate_description(description)

    if not due_date:
        raise ValueError("Due date cannot be empty.")

    return True
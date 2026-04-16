# tasks.py — Python Task Manager
# Core task management logic

from datetime import date


VALID_PRIORITIES = ["low", "medium", "high"]
VALID_STATUSES   = ["pending", "in_progress", "completed"]


def create_task(title: str, priority: str = "medium") -> dict:
    """Create a new task dictionary.

    Args:
        title: Short description of the task.
        priority: Task priority — 'low', 'medium', or 'high'.

    Returns:
        A task dict with id, title, priority, status, and created_date.

    Raises:
        ValueError: If title is blank or priority is invalid.
    """
    if not title.strip():
        raise ValueError("Task title cannot be blank")
    if priority not in VALID_PRIORITIES:
        raise ValueError(
            f"Invalid priority '{priority}'. Must be one of: {VALID_PRIORITIES}"
        )
    return {
        "title":        title.strip(),
        "priority":     priority,
        "status":       "pending",
        "created_date": str(date.today()),
    }


def complete_task(task: dict) -> dict:
    """Mark a task as completed.

    Args:
        task: A task dict created by create_task().

    Returns:
        Updated task dict with status set to 'completed'.

    Raises:
        ValueError: If the task is already completed.
    """
    if task["status"] == "completed":
        raise ValueError(f"Task '{task['title']}' is already completed")
    updated = task.copy()
    updated["status"] = "completed"
    return updated


def filter_tasks(tasks: list[dict], status: str) -> list[dict]:
    """Filter a list of tasks by status.

    Args:
        tasks: List of task dicts.
        status: Status to filter by — 'pending', 'in_progress', or 'completed'.

    Returns:
        List of tasks matching the given status.

    Raises:
        ValueError: If status is not a valid option.
    """
    if status not in VALID_STATUSES:
        raise ValueError(
            f"Invalid status '{status}'. Must be one of: {VALID_STATUSES}"
        )
    return [t for t in tasks if t["status"] == status]


def get_high_priority_tasks(tasks: list[dict]) -> list[dict]:
    """Return only tasks with high priority.

    Args:
        tasks: List of task dicts.

    Returns:
        List of task dicts where priority is 'high'.
    """
    return [t for t in tasks if t["priority"] == "high"]


# TODO: add a sort_tasks function that sorts by priority (high first)
# TODO: add a due_date field to tasks in a future version
def summarise_tasks(tasks: list[dict]) -> dict:
    """Return a summary of task counts by status and priority.

    Args:
        tasks: List of task dicts created by create_task().

    Returns:
        A dict with keys 'total', 'pending', 'completed', and 'high_priority',
        each mapped to an integer count.
    """
    total     = len(tasks)
    pending   = len([t for t in tasks if t["status"] == "pending"])
    completed = len([t for t in tasks if t["status"] == "completed"])
    high      = len([t for t in tasks if t["priority"] == "high"])
    return {
        "total":     total,
        "pending":   pending,
        "completed": completed,
        "high_priority": high,
    }

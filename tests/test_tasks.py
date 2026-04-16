# tests/test_tasks.py — Task Manager Tests

import pytest
from tasks import (
    create_task,
    complete_task,
    filter_tasks,
    get_high_priority_tasks,
    summarise_tasks,
)


# ── create_task ────────────────────────────────────────────────────────────

def test_create_task_returns_dict_with_correct_fields():
    task = create_task("Write unit tests", "high")
    assert task["title"]    == "Write unit tests"
    assert task["priority"] == "high"
    assert task["status"]   == "pending"
    assert "created_date"   in task


def test_create_task_default_priority_is_medium():
    task = create_task("Review PR")
    assert task["priority"] == "medium"


def test_create_task_blank_title_raises():
    with pytest.raises(ValueError):
        create_task("   ")


def test_create_task_invalid_priority_raises():
    with pytest.raises(ValueError):
        create_task("Do something", "urgent")


# ── complete_task ──────────────────────────────────────────────────────────

def test_complete_task_sets_status_to_completed():
    task = create_task("Fix bug", "high")
    done = complete_task(task)
    assert done["status"] == "completed"


def test_complete_task_does_not_modify_original():
    task = create_task("Fix bug", "high")
    complete_task(task)
    assert task["status"] == "pending"


def test_complete_task_already_completed_raises():
    task = create_task("Fix bug", "high")
    done = complete_task(task)
    with pytest.raises(ValueError):
        complete_task(done)


# ── filter_tasks ───────────────────────────────────────────────────────────

def test_filter_tasks_returns_only_matching_status():
    tasks = [
        create_task("Task A", "high"),
        create_task("Task B", "low"),
    ]
    tasks[0] = complete_task(tasks[0])
    result = filter_tasks(tasks, "completed")
    assert len(result) == 1
    assert result[0]["title"] == "Task A"


def test_filter_tasks_invalid_status_raises():
    with pytest.raises(ValueError):
        filter_tasks([], "done")


# ── get_high_priority_tasks ────────────────────────────────────────────────

def test_get_high_priority_tasks_returns_correct_tasks():
    tasks = [
        create_task("High task",   "high"),
        create_task("Medium task", "medium"),
        create_task("Low task",    "low"),
    ]
    result = get_high_priority_tasks(tasks)
    assert len(result) == 1
    assert result[0]["title"] == "High task"


def test_get_high_priority_tasks_empty_list_returns_empty():
    assert get_high_priority_tasks([]) == []


# ── summarise_tasks ────────────────────────────────────────────────────────

def test_summarise_tasks_returns_correct_counts():
    tasks = [
        create_task("Task A", "high"),
        create_task("Task B", "low"),
    ]
    tasks[0] = complete_task(tasks[0])
    summary = summarise_tasks(tasks)
    assert summary["total"]        == 2
    assert summary["completed"]    == 1
    assert summary["pending"]      == 1
    assert summary["high_priority"] == 1

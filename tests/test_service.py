"""Tests for the task service."""

import pytest

from taskflow.models import Status, TaskCreate
from taskflow.repository import InMemoryTaskRepository, TaskNotFoundError
from taskflow.service import TaskService, calculate_completion_rate


def make_service() -> TaskService:
    """Build a task service backed by a fresh in-memory repository."""
    return TaskService(InMemoryTaskRepository())


def test_create_and_list_tasks():
    # Arrange
    service = make_service()

    # Act
    service.create_task(TaskCreate(title="A"))
    service.create_task(TaskCreate(title="B"))

    # Assert
    assert len(service.list_tasks()) == 2


def test_complete_task_marks_done():
    # Arrange
    service = make_service()
    task = service.create_task(TaskCreate(title="A"))

    # Act
    completed = service.complete_task(task.id)

    # Assert
    assert completed.status is Status.DONE


def test_reopen_task_marks_todo():
    # Arrange
    service = make_service()
    task = service.create_task(TaskCreate(title="A"))
    service.complete_task(task.id)

    # Act
    reopened = service.reopen_task(task.id)

    # Assert
    assert reopened.status is Status.TODO


def test_reopen_todo_task_remains_todo():
    # Arrange
    service = make_service()
    task = service.create_task(TaskCreate(title="A"))

    # Act
    reopened = service.reopen_task(task.id)

    # Assert
    assert reopened.status is Status.TODO


def test_reopen_missing_task_raises():
    # Arrange
    service = make_service()

    # Act / Assert
    with pytest.raises(TaskNotFoundError):
        service.reopen_task(999)


def test_completion_rate_with_no_tasks_is_zero():
    # Arrange / Act
    rate = calculate_completion_rate([])

    # Assert
    assert rate == 0.0


def test_completion_rate_counts_done_tasks():
    # Arrange
    service = make_service()
    first = service.create_task(TaskCreate(title="A"))
    service.create_task(TaskCreate(title="B"))
    service.complete_task(first.id)

    # Act
    rate = calculate_completion_rate(service.list_tasks())

    # Assert
    assert rate == 0.5

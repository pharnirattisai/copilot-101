"""Tests for the in-memory task repository."""

import pytest

from taskflow.models import Status, TaskCreate
from taskflow.repository import InMemoryTaskRepository, TaskNotFoundError


def test_add_assigns_incrementing_ids():
    # Arrange
    repo = InMemoryTaskRepository()

    # Act
    first = repo.add(TaskCreate(title="First"))
    second = repo.add(TaskCreate(title="Second"))

    # Assert
    assert first.id == 1
    assert second.id == 2


def test_get_returns_stored_task():
    # Arrange
    repo = InMemoryTaskRepository()
    created = repo.add(TaskCreate(title="Write docs"))

    # Act
    fetched = repo.get(created.id)

    # Assert
    assert fetched == created


def test_get_missing_task_raises():
    # Arrange
    repo = InMemoryTaskRepository()

    # Act / Assert
    with pytest.raises(TaskNotFoundError):
        repo.get(999)


def test_update_status_changes_status():
    # Arrange
    repo = InMemoryTaskRepository()
    created = repo.add(TaskCreate(title="Ship feature"))

    # Act
    updated = repo.update_status(created.id, Status.DONE)

    # Assert
    assert updated.status is Status.DONE

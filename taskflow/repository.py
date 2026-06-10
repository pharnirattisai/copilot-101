"""In-memory persistence layer for tasks."""

from __future__ import annotations

from taskflow.models import Status, Task, TaskCreate


class TaskNotFoundError(Exception):
    """Raised when a requested task does not exist."""


class InMemoryTaskRepository:
    """Stores tasks in a dictionary keyed by task id.

    This is a simple, dependency-free store intended for demos and tests.
    Data is not persisted across process restarts.
    """

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, data: TaskCreate) -> Task:
        """Create and store a new task.

        Args:
            data: The fields describing the task to create.

        Returns:
            The newly created task, including its assigned id.
        """
        task = Task(
            id=self._next_id,
            title=data.title,
            description=data.description,
            priority=data.priority,
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task:
        """Return the task with the given id.

        Args:
            task_id: The id of the task to fetch.

        Returns:
            The matching task.

        Raises:
            TaskNotFoundError: If no task has the given id.
        """
        try:
            return self._tasks[task_id]
        except KeyError as exc:
            raise TaskNotFoundError(f"Task {task_id} does not exist") from exc

    def list_all(self) -> list[Task]:
        """Return every stored task in insertion order."""
        return list(self._tasks.values())

    def update_status(self, task_id: int, status: Status) -> Task:
        """Update the status of an existing task.

        Args:
            task_id: The id of the task to update.
            status: The new status to set.

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task has the given id.
        """
        task = self.get(task_id)
        updated = task.model_copy(update={"status": status})
        self._tasks[task_id] = updated
        return updated

    def delete(self, task_id: int) -> None:
        """Delete the task with the given id.

        Args:
            task_id: The id of the task to delete.

        Raises:
            TaskNotFoundError: If no task has the given id.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task {task_id} does not exist")
        del self._tasks[task_id]

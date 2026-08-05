"""Business logic for managing tasks."""

from __future__ import annotations

from taskflow.models import Status, Task, TaskCreate
from taskflow.repository import InMemoryTaskRepository


def calculate_completion_rate(tasks: list[Task]) -> float:
    """Calculate the share of tasks that are completed.

    Args:
        tasks: The tasks to evaluate.

    Returns:
        The fraction of tasks with status DONE, as a value between 0.0
        and 1.0. Returns 0.0 when there are no tasks.
    """
    if not tasks:
        return 0.0
    done = sum(1 for task in tasks if task.status is Status.DONE)
    return done / len(tasks)


class TaskService:
    """Coordinates task operations on top of a repository."""

    def __init__(self, repository: InMemoryTaskRepository) -> None:
        self._repository = repository

    def create_task(self, data: TaskCreate) -> Task:
        """Create a new task.

        Args:
            data: The fields describing the task to create.

        Returns:
            The newly created task.
        """
        return self._repository.add(data)

    def get_task(self, task_id: int) -> Task:
        """Return a single task by id."""
        return self._repository.get(task_id)

    def list_tasks(self) -> list[Task]:
        """Return all tasks."""
        return self._repository.list_all()

    def complete_task(self, task_id: int) -> Task:
        """Mark a task as done.

        Args:
            task_id: The id of the task to complete.

        Returns:
            The updated task.
        """
        return self._repository.update_status(task_id, Status.DONE)

    def reopen_task(self, task_id: int) -> Task:
        """Mark a task as todo.

        Args:
            task_id: The id of the task to reopen.

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task has the given id.
        """
        return self._repository.update_status(task_id, Status.TODO)

    def delete_task(self, task_id: int) -> None:
        """Delete a task by id."""
        self._repository.delete(task_id)

    def get_statistics(self):
        total = len(self.list_tasks())
        completion_rate = calculate_completion_rate(self.list_tasks())
        return {"total": total, "completion_rate": completion_rate}

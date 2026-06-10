"""A small command-line interface for TaskFlow."""

from __future__ import annotations

import argparse

from taskflow.models import TaskCreate
from taskflow.repository import InMemoryTaskRepository
from taskflow.service import TaskService


def build_service() -> TaskService:
    """Create a task service backed by an in-memory repository."""
    return TaskService(InMemoryTaskRepository())


def main(argv: list[str] | None = None) -> None:
    """Run the TaskFlow command-line interface.

    Args:
        argv: Optional list of command-line arguments, mainly for testing.
    """
    parser = argparse.ArgumentParser(description="TaskFlow task manager")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")

    subparsers.add_parser("list", help="List all tasks")

    args = parser.parse_args(argv)
    service = build_service()

    if args.command == "add":
        task = service.create_task(TaskCreate(title=args.title))
        print(f"Created task {task.id}: {task.title}")
    elif args.command == "list":
        for task in service.list_tasks():
            print(f"[{task.id}] {task.title} ({task.status.value})")


if __name__ == "__main__":
    main()

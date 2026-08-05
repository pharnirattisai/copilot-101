"""Domain models for the OctoTask task manager."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum, IntEnum

from pydantic import BaseModel, Field


class Status(str, Enum):
    """Lifecycle states a task can move through."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class Priority(IntEnum):
    """Relative importance of a task.

    Uses integer values so tasks can be sorted directly by priority,
    where a higher value means a more important task.
    """

    LOW = 1
    MEDIUM = 2
    HIGH = 3


class TaskCreate(BaseModel):
    """Fields required to create a new task."""

    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)
    priority: Priority = Priority.MEDIUM


class Task(BaseModel):
    """A single unit of work tracked by OctoTask."""

    id: int
    title: str
    description: str = ""
    status: Status = Status.TODO
    priority: Priority = Priority.MEDIUM
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

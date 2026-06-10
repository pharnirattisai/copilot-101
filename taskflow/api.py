"""HTTP API for TaskFlow built with FastAPI."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException

from taskflow.models import Task, TaskCreate
from taskflow.repository import InMemoryTaskRepository, TaskNotFoundError
from taskflow.service import TaskService

app = FastAPI(title="TaskFlow API", version="0.1.0")

_service = TaskService(InMemoryTaskRepository())


def get_service() -> TaskService:
    """Return the shared task service instance."""
    return _service


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate) -> Task:
    """Create a new task."""
    return get_service().create_task(payload)


@app.get("/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    """Return all tasks."""
    return get_service().list_tasks()


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    """Return a single task by id."""
    try:
        return get_service().get_task(task_id)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/tasks/{task_id}/complete", response_model=Task)
def complete_task(task_id: int) -> Task:
    """Mark a task as done."""
    try:
        return get_service().complete_task(task_id)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    """Delete a task by id."""
    try:
        get_service().delete_task(task_id)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

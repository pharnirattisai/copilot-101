"""HTTP API for TaskFlow built with FastAPI."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from taskflow.models import Priority, Task, TaskCreate
from taskflow.repository import InMemoryTaskRepository, TaskNotFoundError
from taskflow.service import TaskService

app = FastAPI(title="TaskFlow API", version="0.1.0")

_STATIC_DIR = Path(__file__).resolve().parent / "static"

_service = TaskService(InMemoryTaskRepository())


def get_service() -> TaskService:
    """Return the shared task service instance."""
    return _service


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    """Serve the TaskFlow web UI.

    Returns:
        The static ``index.html`` page that drives the browser UI.
    """
    return FileResponse(_STATIC_DIR / "index.html")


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


@app.post("/tasks/{task_id}/reopen", response_model=Task)
def reopen_task(task_id: int) -> Task:
    """Mark a task as todo."""
    try:
        return get_service().reopen_task(task_id)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    """Delete a task by id."""
    try:
        get_service().delete_task(task_id)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


def _seed_demo_tasks(service: TaskService) -> None:
    """Add a few sample tasks so the web UI is populated on first load.

    Args:
        service: The shared task service to seed. Left untouched if it already
            holds tasks.
    """
    if service.list_tasks():
        return
    service.create_task(
        TaskCreate(
            title="Write the demo script",
            description="Outline the 60-minute Copilot session",
            priority=Priority.HIGH,
        )
    )
    service.create_task(
        TaskCreate(
            title="Review the API conventions",
            description="Check status codes and error handling",
            priority=Priority.MEDIUM,
        )
    )
    done = service.create_task(
        TaskCreate(title="Set up the project", priority=Priority.LOW)
    )
    service.complete_task(done.id)


_seed_demo_tasks(_service)

app.mount("/static", StaticFiles(directory=_STATIC_DIR), name="static")

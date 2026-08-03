"""Tests for the TaskFlow HTTP API."""

from fastapi.testclient import TestClient

from taskflow.api import app


client = TestClient(app)


def test_reopen_task_returns_todo_task():
    """Reopen a completed task through the API."""
    # Arrange
    created = client.post("/tasks", json={"title": "Reopen me"}).json()
    client.post(f"/tasks/{created['id']}/complete")

    # Act
    response = client.post(f"/tasks/{created['id']}/reopen")

    # Assert
    assert response.status_code == 200
    assert response.json()["status"] == "todo"


def test_reopen_unknown_task_returns_not_found():
    """Return 404 when reopening a task that does not exist."""
    # Act
    response = client.post("/tasks/999999/reopen")

    # Assert
    assert response.status_code == 404

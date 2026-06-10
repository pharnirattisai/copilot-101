# TaskFlow

A small task-manager service used to demonstrate **GitHub Copilot** in VS Code.

TaskFlow is intentionally simple: it has clean, documented code to explore,
a few deliberate gaps to fill, and room to add a feature live. It is the
sample project for the *GitHub Copilot 101* session.

> **Presenter?** The full run-of-show is in [DEMO_SCRIPT.md](DEMO_SCRIPT.md)
> and a prompt-writing reference is in
> [docs/PROMPT_CRAFTING_CHEATSHEET.md](docs/PROMPT_CRAFTING_CHEATSHEET.md).

## What's inside

```
taskflow/
  models.py       # Pydantic models: Task, TaskCreate, Status, Priority
  repository.py   # InMemoryTaskRepository (CRUD)
  service.py      # TaskService: business logic
  api.py          # FastAPI HTTP API
  cli.py          # tiny command-line interface
tests/
  test_repository.py
  test_service.py
.github/
  copilot-instructions.md   # team coding standards Copilot follows
```

## Getting started

> **Requires Python 3.11+.** On this demo machine the default `python3` is 3.9,
> so use the Homebrew `python3.12` explicitly when creating the environment.

```bash
# 1. Create and activate a virtual environment (Python 3.11+)
python3.12 -m venv .venv      # if your default python3 is already 3.11+, `python3 -m venv .venv` is fine
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the tests (should be green)
pytest

# 4. Run the API
uvicorn taskflow.api:app --reload
# then open http://127.0.0.1:8000/docs
```

## The API

| Method | Path                     | Description          |
| ------ | ------------------------ | -------------------- |
| POST   | `/tasks`                 | Create a task        |
| GET    | `/tasks`                 | List all tasks       |
| GET    | `/tasks/{task_id}`       | Get one task         |
| POST   | `/tasks/{task_id}/complete` | Mark a task done  |
| DELETE | `/tasks/{task_id}`       | Delete a task        |

## The CLI

```bash
python -m taskflow.cli add "Write the demo script"
python -m taskflow.cli list
```

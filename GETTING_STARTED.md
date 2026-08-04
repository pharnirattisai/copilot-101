# Getting Started with OctoTask

Welcome! **OctoTask** is the sample project for the *GitHub Copilot 101* session.
It's a small, intentionally simple task-manager service (FastAPI + a vanilla
HTML/CSS/JS web UI) that we'll explore and extend live with GitHub Copilot.

This guide gets you from zero to a running app in a few minutes so you can
**code along**.

---

## Prerequisites

You'll need these installed before we start:

| Tool | Version | Check with |
| ---- | ------- | ---------- |
| **Python** | 3.11 or newer (recommended) | `python3 --version` |
| **Git** | any recent | `git --version` |
| A terminal | — | macOS Terminal, iTerm, or the VS Code terminal |

> Don't have Python 3.11+? Install it from [python.org](https://www.python.org/downloads/)
> or, on macOS, with Homebrew: `brew install python@3.12`.
>
> **On a Mac, `python3` is often the system 3.9.** OctoTask still runs there, so
> you can follow along — but if you installed a newer Python, prefer it
> explicitly (`python3.12 -m venv .venv`) so your versions match the session.

---

## 1. Get the code

**Option A — Clone with Git (recommended):**

```bash
git clone https://github.com/pharnirattisai/copilot-101.git
cd copilot-101
```

**Option B — Download a ZIP:**

1. Open <https://github.com/pharnirattisai/copilot-101>
2. Click the green **Code** button → **Download ZIP**
3. Unzip it, then `cd` into the folder in your terminal.

---

## 2. Create a virtual environment

A virtual environment keeps this project's dependencies isolated from the rest
of your system.

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows (PowerShell)
```

Your prompt should now start with `(.venv)`.

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

This installs FastAPI, Uvicorn, Pydantic, and pytest.

---

## 4. Run the tests

Confirm everything works — the suite should be green:

```bash
pytest
```

You should see all tests pass.

---

## 5. Run the app

Start the API and web UI:

```bash
uvicorn taskflow.api:app --reload
```

Then open your browser to:

- **Web UI:** <http://127.0.0.1:8000/>
- **Interactive API docs:** <http://127.0.0.1:8000/docs>

Add a task, mark it done, and delete it — all from the browser. Press
`Ctrl+C` in the terminal to stop the server.

---

## 6. (Optional) Try the CLI

In a second terminal (with `.venv` activated):

```bash
python -m taskflow.cli add "Write the demo script"
python -m taskflow.cli list
```

> **Expect `list` to print nothing — that's correct, not a bug.** OctoTask stores
> tasks in memory, and each command runs as its own process, so the second
> command starts from an empty store. The web UI keeps its tasks because the
> server stays running between requests. Making storage persistent is a great
> thing to try with Copilot after the session.

---

## 7. Install GitHub Copilot CLI (to follow along)

Part of the session uses **GitHub Copilot CLI**, which brings Copilot's coding
agent into your terminal. On macOS:

```bash
brew install --cask copilot-cli
```

Then verify and sign in:

```bash
copilot --version
copilot          # launches the CLI; follow the prompts to sign in
```

> Other platforms and details:
> <https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli>
> A GitHub Copilot subscription (including free tier) is required to sign in.

---

## What's in the project

```
taskflow/
  models.py       # Pydantic models: Task, TaskCreate, Status, Priority
  repository.py   # InMemoryTaskRepository (CRUD)
  service.py      # TaskService: business logic
  api.py          # FastAPI HTTP API + serves the web UI
  cli.py          # tiny command-line interface
  static/         # web UI: index.html, style.css, app.js (vanilla JS)
tests/
  test_repository.py
  test_service.py
.github/
  copilot-instructions.md   # team coding standards Copilot follows
docs/
  PROMPT_CRAFTING_CHEATSHEET.md   # prompt-writing reference
```

Two highlights worth opening:

- **`.github/copilot-instructions.md`** — the coding standards Copilot reads
  automatically and applies to every suggestion in this repo.
- **`docs/PROMPT_CRAFTING_CHEATSHEET.md`** — a quick reference for writing
  effective Copilot prompts during the session.

---

## Troubleshooting

| Problem | Fix |
| ------- | --- |
| `command not found: python3` | Install Python 3.11+ (see Prerequisites). |
| `pip: command not found` | Activate the venv first: `source .venv/bin/activate`. |
| Port 8000 already in use | Run on another port: `uvicorn taskflow.api:app --reload --port 8001`. |
| Tests fail right after cloning | Make sure the venv is active and dependencies installed (steps 2–3). |
| `(.venv)` not showing | Re-run `source .venv/bin/activate` in the project folder. |

---

You're ready. Keep the app running and follow along — we'll explore the code
and add features together with GitHub Copilot. 🚀

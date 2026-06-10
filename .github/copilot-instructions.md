# GitHub Copilot Instructions — TaskFlow

These instructions tell GitHub Copilot how to write code in this repository.
Copilot automatically reads this file and applies the guidance below to chat
answers, edits, and Agent-mode changes.

## Project context

TaskFlow is a small task-manager service. The stack is:

- Python 3.11+
- FastAPI for the HTTP API
- Pydantic v2 for data models
- pytest for tests

## Coding style

- Follow PEP 8 and keep functions small and focused.
- Use full type hints on every function signature and return value.
- Write Google-style docstrings for every public function, method, and class
  (an `Args:`, `Returns:`, and `Raises:` section where relevant).
- Prefer clear, descriptive names over comments. Add comments only to explain
  *why*, not *what*.

## API conventions

- Define request and response shapes with Pydantic models.
- Return correct HTTP status codes (201 on create, 204 on delete).
- Raise `HTTPException` for error cases instead of returning error dicts.

## Testing conventions

- Put tests in the `tests/` directory; name files `test_*.py`.
- Structure each test using the Arrange-Act-Assert pattern with brief comments.
- Cover the happy path and at least one edge case for new behavior.

## Tone

- Be concise. When making a non-trivial change, briefly explain your reasoning.

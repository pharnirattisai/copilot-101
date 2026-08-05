# GitHub Copilot Instructions — OctoTask

These instructions tell GitHub Copilot how to write code in this repository.
Copilot automatically reads this file and applies the guidance below to chat
answers, edits, and Agent-mode changes.

## Project context

OctoTask is a small task-manager service. The stack is:

- Python 3.11+
- FastAPI for the HTTP API
- Pydantic v2 for data models
- pytest for tests
- Vanilla HTML, CSS, and JavaScript for the web UI (no front-end framework,
  no build step), served as static files by FastAPI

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

## Front-end / Web UI conventions

- Use plain HTML, CSS, and JavaScript. Do not add a front-end framework or a
  build step. The browser talks to the JSON API with `fetch`.
- Write semantic HTML5. Give every control an accessible name: a `<label>` for
  inputs and an `aria-label` on icon-only buttons.
- Define colors, spacing, and other design values as CSS custom properties in
  `:root`. Reference the variables in rules instead of hard-coding values.
- Theme the page with a `data-theme` attribute on the root `<html>` element and
  support both `light` and `dark`. Pick the initial theme from the user's saved
  preference, falling back to the `prefers-color-scheme` media query.
- Persist user preferences (such as the chosen theme) in `localStorage`.
- Keep text and interactive elements at WCAG AA contrast in every theme.

## Testing conventions

- Put tests in the `tests/` directory; name files `test_*.py`.
- Structure each test using the Arrange-Act-Assert pattern with brief comments.
- Cover the happy path and at least one edge case for new behavior.

## Tone

- Be concise. When making a non-trivial change, briefly explain your reasoning.

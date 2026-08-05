// OctoTask web UI: talks to the JSON API with fetch and renders the task list.

const API_BASE = "/tasks";
const THEME_STORAGE_KEY = "taskflow-theme";

const PRIORITY_LABELS = { 1: "Low", 2: "Medium", 3: "High" };
const STATUS_LABELS = {
  todo: "To do",
  in_progress: "In progress",
  done: "Done",
};

const form = document.getElementById("task-form");
const titleInput = document.getElementById("task-title");
const descriptionInput = document.getElementById("task-description");
const priorityInput = document.getElementById("task-priority");
const list = document.getElementById("task-list");
const emptyState = document.getElementById("empty-state");
const themeToggle = document.getElementById("theme-toggle");

// Resolve the initial theme: a saved choice if present, else the OS preference.
function getInitialTheme() {
  const saved = localStorage.getItem(THEME_STORAGE_KEY);
  if (saved === "light" || saved === "dark") {
    return saved;
  }
  const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  return prefersDark ? "dark" : "light";
}

// Apply a theme to the document and update the toggle's accessible state.
function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  const isDark = theme === "dark";
  themeToggle.setAttribute("aria-pressed", String(isDark));
  themeToggle.setAttribute(
    "aria-label",
    isDark ? "Switch to light theme" : "Switch to dark theme"
  );
  themeToggle.querySelector(".theme-toggle__icon").textContent = isDark
    ? "☀️"
    : "🌙";
}

// Flip between light and dark and remember the choice.
function toggleTheme() {
  const next =
    document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  localStorage.setItem(THEME_STORAGE_KEY, next);
  applyTheme(next);
}

// Fetch every task from the API and render the list.
async function loadTasks() {
  const response = await fetch(API_BASE);
  if (!response.ok) {
    throw new Error(`Failed to load tasks: ${response.status}`);
  }
  const tasks = await response.json();
  renderTasks(tasks);
}

// Render the given tasks into the list, toggling the empty state.
function renderTasks(tasks) {
  list.replaceChildren(...tasks.map(createTaskElement));
  emptyState.hidden = tasks.length > 0;
}

// Build the list item for a single task, including its action buttons.
function createTaskElement(task) {
  const item = document.createElement("li");
  item.className = "task";
  if (task.status === "done") {
    item.classList.add("task--done");
  }

  const body = document.createElement("div");
  body.className = "task__body";

  const title = document.createElement("p");
  title.className = "task__title";
  title.textContent = task.title;
  body.append(title);

  if (task.description) {
    const description = document.createElement("p");
    description.className = "task__description";
    description.textContent = task.description;
    body.append(description);
  }

  const meta = document.createElement("div");
  meta.className = "task__meta";
  meta.append(
    createBadge(STATUS_LABELS[task.status], `status-${task.status}`),
    createBadge(PRIORITY_LABELS[task.priority], `priority-${task.priority}`)
  );
  body.append(meta);

  const actions = document.createElement("div");
  actions.className = "task__actions";
  if (task.status !== "done") {
    const completeButton = document.createElement("button");
    completeButton.type = "button";
    completeButton.className = "btn btn--ghost";
    completeButton.textContent = "Done";
    completeButton.addEventListener("click", () => completeTask(task.id));
    actions.append(completeButton);
  }
  const deleteButton = document.createElement("button");
  deleteButton.type = "button";
  deleteButton.className = "btn btn--danger";
  deleteButton.textContent = "Delete";
  deleteButton.addEventListener("click", () => deleteTask(task.id));
  actions.append(deleteButton);

  item.append(body, actions);
  return item;
}

// Build a labelled badge element for a status or priority value.
function createBadge(label, modifier) {
  const badge = document.createElement("span");
  badge.className = `badge badge--${modifier}`;
  badge.textContent = label;
  return badge;
}

// Create a task from the form, then refresh the list.
async function addTask(event) {
  event.preventDefault();
  const payload = {
    title: titleInput.value.trim(),
    description: descriptionInput.value.trim(),
    priority: Number(priorityInput.value),
  };

  const response = await fetch(API_BASE, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!response.ok) {
    throw new Error(`Failed to create task: ${response.status}`);
  }

  form.reset();
  titleInput.focus();
  await loadTasks();
}

// Mark a task as done, then refresh the list.
async function completeTask(taskId) {
  const response = await fetch(`${API_BASE}/${taskId}/complete`, {
    method: "POST",
  });
  if (!response.ok) {
    throw new Error(`Failed to complete task: ${response.status}`);
  }
  await loadTasks();
}

// Delete a task, then refresh the list.
async function deleteTask(taskId) {
  const response = await fetch(`${API_BASE}/${taskId}`, { method: "DELETE" });
  if (!response.ok) {
    throw new Error(`Failed to delete task: ${response.status}`);
  }
  await loadTasks();
}

applyTheme(getInitialTheme());
themeToggle.addEventListener("click", toggleTheme);
form.addEventListener("submit", addTask);
loadTasks();

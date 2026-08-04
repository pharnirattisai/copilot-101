# Prompt Crafting Cheat Sheet

A one-page reference for writing prompts that get great results from GitHub
Copilot. The examples all come from the **OctoTask** demo, so they should feel
familiar after the session.

> **The mental model:** Copilot is a brilliant, fast pair programmer who only
> knows what you tell it *and* what it can see. Better context + clearer ask =
> better output.

---

## The 5 habits of a good prompt

### 1. Give it context
Tell Copilot what to look at. The current file and your selection come along
automatically; add more deliberately.

- Attach a file with the **Add Context** button or `#file`.
- Search the whole repo with **`#codebase`**.
- Select the exact code you mean before you ask.

| ❌ Vague                          | ✅ With context                                            |
| --------------------------------- | --------------------------------------------------------- |
| "How does this app work?"         | "`#codebase` What does this project do and its main parts?"|
| "Explain this."                   | *(select the function)* "Explain this function's edge cases."|

### 2. Be specific and constrain the answer
State the *what*, the *where*, and the *rules*. Name files, functions, types,
and the exact behavior you want.

- ❌ "Add filtering to tasks."
- ✅ "Add a `filter_tasks` method to `TaskService` and expose it via the
  `GET /tasks` endpoint using optional query params (`status`, `priority`,
  `keyword`). Keyword match should be case-insensitive."

### 3. Show, don't just tell
Examples and signatures steer Copilot more than adjectives.

- Write the **function signature + docstring**, then let autocomplete fill the
  body (you saw this with `sort_tasks_by_priority`).
- Paste a sample input/output, or point at an existing function and say
  "follow this pattern."

### 4. Work in steps — plan, then build, then iterate
Don't ask for everything at once. For anything non-trivial:

1. **Plan** first: *"...just give me a step-by-step plan, don't write code yet."*
2. **Review** and refine the plan.
3. **Build** with Agent mode.
4. **Iterate**: *"Now also handle the empty-list case and add a test for it."*

Small, reviewable steps beat one giant prompt.

### 5. Let the repo carry your standards
Anything you'd otherwise repeat in every prompt belongs in
**`.github/copilot-instructions.md`** — stack, style, docstring format, test
conventions. Copilot reads it automatically, so you don't have to say
"use type hints and Google-style docstrings" every single time.

---

## A reusable prompt template

```
Goal:    <what you want, in one sentence>
Context: <files / #codebase / the selection that matters>
Constraints: <rules: naming, types, status codes, patterns to follow>
Output:  <a plan? code? tests? an explanation for a beginner?>
```

**Filled in (from the demo):**
```
Goal:    Let users filter and search their tasks.
Context: taskflow/service.py and taskflow/api.py.
Constraints: combinable filters (status, priority, keyword); keyword is
             case-insensitive; keep GET /tasks working with no filters;
             follow our coding standards.
Output:  First a step-by-step plan. After I approve it, the code plus pytest
         tests, then run the tests.
```

---

## Pick the right mode for the ask

| You want to…                        | Use mode | Example                                  |
| ----------------------------------- | -------- | ---------------------------------------- |
| Understand or explain code          | **Ask**  | "Explain this file like I'm new here."   |
| Decide *how* to make a change       | **Plan** | "Plan the changes; don't code yet."      |
| Actually make the change end-to-end | **Agent**| "Implement the plan and run the tests."  |
| Edit right where the cursor is      | **Inline chat** (`⌘I`) | "`/doc`", "convert this to TypeScript" |
| Finish the line/function you're typing | **Autocomplete** | *(just keep typing)*               |

---

## Quick wins to remember

- **Stuck understanding code?** Ask mode + the file in context.
- **Repetitive code?** Write the intent (name/comment) and let autocomplete go.
- **Undocumented function?** Inline chat → `/doc`.
- **Need it in another language?** Inline chat or Ask → "convert this to X."
- **Shipping a feature?** Plan → review → Agent → tests.
- **Same correction every time?** Move it into `copilot-instructions.md`.

> The best prompt is often a short, specific ask plus the right context —
> not a long, clever paragraph.

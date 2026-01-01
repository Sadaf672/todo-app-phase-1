---
id: 1
title: todo-app-constitution
stage: constitution
date_iso: 2025-12-29
surface: agent
model: Qwen
feature: none
branch: main
user: LATITUDE
command: /sp.constitution
labels:
  - constitution
  - todo-app
  - python
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
  - README.md
tests_yaml: []
---

# Prompt History Record: Todo App Constitution

## User Input

```
$ARGUMENTS
```

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution You are an expert Spec-Driven Development architect using Spec-Kit Plus principles.

Generate a complete constitution.md file for a Python command-line Todo application project (Phase I: In-Memory Console App).

The project is a hackathon MVP with these core features:
- Add tasks (with title and description)
- View all tasks (with ID, title, description, and completion status indicator like [ ] or [x])
- Update task details by ID
- Delete task by ID
- Mark task as complete/incomplete by ID

All data is stored in-memory only (no persistence yet).

Key non-negotiable principles (Constitution rules) to enforce throughout the entire project lifecycle:

1. Use Python 3.13+ exclusively.
2. Project managed with UV for virtual environments, dependencies, and scripting.
3. Follow clean code principles: meaningful names, small functions, single responsibility, DRY, proper type hints, docstrings.
4. Proper project structure:
   - /src/todo_app/ for main package (with __init__.py, main.py, models.py, cli.py etc.)
   - specs/history/ for all specification artifacts
   - constitution.md at root
   - README.md with clear setup (uv venv, uv pip install, uv run) and usage instructions
5. Data model: Use a simple dataclass for Task (id: int, title: str, description: str, completed: bool)
6. Tasks stored in a global list or simple repository class in memory.
7. CLI implemented with argparse or click (prefer click if adding dependency is ok, else argparse).
8. All user-facing output must be clean, formatted tables or numbered lists with status indicators.
9. Error handling: Graceful handling of invalid IDs, empty inputs, etc.
10. No external dependencies beyond standard library if possible (but click or rich allowed if justified for better UX).
11. 100% type-annotated code.
12. Follow PEP8 style with black formatting.
13. Spec-Driven: All changes must go through specification → plan → implementation cycle.
14. Testing mindset from start (even if no tests yet, design should be testable).

Write the constitution.md in Markdown format.

Start with a header: # Project Constitution

Then a brief intro paragraph explaining the purpose.

Then a numbered or bulleted list of all non-negotiable rules.

End with a note: "Any deviation from these rules requires explicit justification and amendment to this constitution."

Make it concise but comprehensive – aim for 20-30 rules max, covering code quality, structure, tech choices, and development process.

## Response Summary

I've successfully created and updated the project constitution for your Python command-line Todo application. Here's a summary of what was done:

1. **Constitution Created**: I've created a comprehensive constitution.md file at `.specify/memory/constitution.md` that outlines 14 non-negotiable principles for your project, including Python 3.13+ exclusivity, UV package management, clean code standards, and more.

2. **Template Updates**: I've updated the following templates to align with the new constitution:
   - `plan-template.md`: Updated the Constitution Check section with specific compliance items
   - `spec-template.md`: Updated functional requirements to reflect the constitution principles
   - `tasks-template.md`: Updated task templates to align with the project structure and requirements

3. **README.md Created**: I've created a README.md file that explains the project setup, usage, and development guidelines in accordance with the constitution.

**New Version**: 1.0.0 (Initial version)
**Bump Rationale**: This is the initial creation of the constitution for the Todo App project.

**Files Updated**:
- `.specify/memory/constitution.md`
- `.specify/templates/plan-template.md`
- `.specify/templates/spec-template.md`
- `.specify/templates/tasks-template.md`
- `README.md` (new file)

**Suggested Commit Message**: `docs: add constitution for Todo App project with development principles`

The constitution establishes clear governance for your project and ensures all contributors follow the same principles throughout the project lifecycle.
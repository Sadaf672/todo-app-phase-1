---
id: 2
title: constitution-amendment-intermediate
stage: constitution
date: 2025-12-31
surface: agent
model: Qwen
feature: todo-app
branch: main
user: LATITUDE
command: /sp.constitution
labels: [constitution, amendment, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - C:\\Users\\LATITUDE\\hackhathon-2\\todo\\.specify/memory/constitution.md
 - C:\\Users\\LATITUDE\\hackhathon-2\\todo\\constitution-amendment-intermediate.md
 - C:\\Users\\LATITUDE\\hackhathon-2\\todo\\.specify/templates/plan-template.md
 - C:\\Users\\LATITUDE\\hackhathon-2\\todo\\.specify/templates/spec-template.md
 - C:\\Users\\LATITUDE\\hackhathon-2\\todo\\.specify/templates/tasks-template.md
tests:
 - null
---

## Prompt

Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.

## Response snapshot

Updated the project constitution to include new features for the Intermediate Level:
1. Priorities: Assign priority levels to tasks (High, Medium, Low)
2. Tags/Categories: Assign multiple tags/labels to tasks (e.g., work, home, personal, urgent)
3. Search & Filter: Search tasks by keyword; filter by status, priority, or tags
4. Sort Tasks: Sort task list by priority, title, or completion status

Modified the constitution file to include these new requirements and updated the following template files to align with the new constitution:
- plan-template.md: Added new constitution check items for priority and tag management
- spec-template.md: Added functional requirements for priority, tags, search, filter, and sort features
- tasks-template.md: Added a new user story phase for priority and tag management with specific tasks

## Outcome

- ✅ Impact: Updated constitution to support intermediate level features while maintaining all previous non-negotiable rules
- 🧪 Tests: No tests added in this update
- 📁 Files: Updated constitution.md, created amendment file, and updated 3 template files
- 🔁 Next prompts: Ready to implement the new features based on updated constitution
- 🧠 Reflection: Successfully extended the constitution to support new features while maintaining backward compatibility

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement the new features based on updated constitution
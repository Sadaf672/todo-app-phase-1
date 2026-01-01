# Plan for Spec 002: Command-Line Interface

**Branch**: `002-cli-interface` | **Date**: 2025-12-30 | **Spec**: [specs/main/spec.md]
**Input**: Feature specification from `/specs/main/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a complete, user-friendly command-line interface for the Todo Console App using only standard library tools. The CLI will integrate with the TaskRepository from Spec 001 and provide menu-based interaction with 5 core options: Add Task, View Tasks, Update Task, Mark Task as Complete, and Delete Task. The implementation will follow all constitution principles, including Python 3.13+ compatibility, clean code standards, and proper project structure.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (argparse for CLI)
**Storage**: JSON file-based persistence (as specified in the updated requirements)
**Testing**: Manual verification based on acceptance criteria
**Target Platform**: Cross-platform console application
**Project Type**: Single project
**Performance Goals**: Fast response times (under 2 seconds for any operation, even with 100 tasks)
**Constraints**: Must follow all constitution principles (clean code, type hints, PEP8, etc.)
**Scale/Scope**: Single-user, local application with shared task list

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Python 3.13+ compatibility confirmed
- [x] UV package management approach verified
- [x] Clean code standards adherence plan
- [x] Project structure aligns with constitution (src/todo_app/, specs/history/, etc.)
- [x] Data model uses Task dataclass with id, title, description, completed fields
- [x] JSON file-based storage approach confirmed (as per updated requirements)
- [x] CLI implementation with argparse planned (stdlib approach)
- [x] User interface will use clean tables/lists with [ ]/[x] indicators
- [x] Error handling strategy for invalid IDs, empty inputs, etc.
- [x] Dependencies minimal and justified (only standard library unless strongly justified)
- [x] 100% type annotation approach confirmed
- [x] PEP8 compliance with black formatting ensured
- [x] Spec-driven development process will be followed (spec → plan → implementation)
- [x] Testable design approach incorporated

## Project Structure

### Documentation (this feature)

```text
specs/main/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── todo_app/            # Main application package
│   ├── __init__.py
│   ├── main.py          # Entry point and core logic
│   ├── models.py        # Task data model with JSON persistence
│   └── cli.py           # CLI menu interface
└── ...

pyproject.toml           # Project configuration with script entry point
```

**Structure Decision**: Single project with CLI interface using standard library. The application will follow the constitution's project structure requirements with the src/todo_app/ directory containing all application code. The JSON persistence will be implemented in the models module.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No constitution violations identified. All requirements have been successfully incorporated into the plan.

## Implementation Approach
- Step-by-step, incremental development
- Pure stdlib (argparse for CLI)
- Separation of concerns: CLI handles I/O only, all business logic stays in repository
- Single shared TaskRepository instance in main.py
- No external dependencies

## Files to Create or Modify
List each file with its exact purpose:
1. src/todo_app/models.py - Contains Task dataclass and TaskRepository with JSON persistence
2. src/todo_app/cli.py - Contains command handler functions for the menu interface
3. src/todo_app/main.py - Entry point with menu navigation and repository instance
4. src/todo_app/__init__.py - Package initialization file
5. pyproject.toml - Project configuration with script entry point

## Step-by-Step Implementation Order
Numbered list of tasks in recommended order:

1. Create models.py with Task dataclass and TaskRepository including JSON persistence methods
2. Create cli.py skeleton with command handler functions (stubs returning placeholder output)
3. Implement the view tasks command first (easiest to test visually)
4. Implement add task command with auto-increment ID via repository
5. Implement update task command with ID and new details
6. Implement delete task command
7. Implement mark task complete/incomplete commands
8. Build main.py with menu interface and navigation logic
9. Create global repository instance in main.py with file loading/saving
10. Add proper error handling and user-friendly messages
11. Format list output as clean table with status indicators [ ] / [x]
12. Add script entry point in pyproject.toml

## Key Decisions & Trade-offs
- argparse vs click: Choosing argparse (stdlib) to avoid external dependencies as per Constitution
- Single vs multiple repository instances: Single global instance in main.py for simplicity in MVP
- Output formatting: Manual f-strings with fixed widths instead of tabulate (no deps)
- JSON persistence: Using standard json module for file operations

## Testing & Validation Strategy
For each acceptance criterion in Spec 002, define how to manually verify:
- Example: "Select Add Task from menu, enter 'Test task' and 'Description' → should display 'Task added with ID 1'"
- "Select View Tasks → should show formatted table with [ ] Test task"
- Test invalid ID cases → should show clear error without traceback
- Test all commands in sequence with 3–4 tasks

## Risk Mitigation
- Edge cases to check: empty task list, very long titles/descriptions, invalid arguments
- Ensure no unhandled exceptions reach user (wrap in try-except where needed)
- Keep repository logic clean — separate concerns between persistence and business logic

## Estimated Effort
- Medium complexity: ~6-8 hours for clean implementation with JSON persistence
- Prioritize models and view tasks first for quick feedback loop

## Out of Scope for this Plan
- Automated tests (will come in future spec)
- Color output or rich tables
- Web interface


<!--
Sync Impact Report:
Version change: 1.0.0 -> 1.1.0
Modified principles: V (Data Model Standardization), VII (CLI Implementation Standard), VIII (User Interface Requirements)
Added sections: XV (Priority and Tag Management), XVI (Backward Compatibility)
Removed sections: N/A
Templates requiring updates: ✅ .specify/templates/plan-template.md, ✅ .specify/templates/spec-template.md, ✅ .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

# Todo App Constitution

This document establishes the non-negotiable principles and governance rules for the Todo App project. All contributors must adhere to these principles throughout the project lifecycle. This constitution serves as the source of truth for development practices, code quality standards, architectural decisions, and project management processes.

## Core Principles

### I. Python 3.13+ Exclusivity
All code must be written in and compatible with Python 3.13 or higher. No downgrades to older Python versions are permitted. This ensures access to the latest language features and security updates.

### II. UV Package Management
The project will use UV for virtual environments, dependencies, and scripting. All developers must use UV for consistency. No pip, conda, or other package managers are allowed for this project.

### III. Clean Code Standards
Follow clean code principles throughout the codebase: use meaningful names, write small functions (ideally <20 lines), implement single responsibility principle, avoid duplication (DRY), include proper type hints, and write comprehensive docstrings.

### IV. Structured Project Organization
Maintain a clear project structure: /src/todo_app/ for the main package (with __init__.py, main.py, models.py, cli.py, etc.), /specs/history/ for all specification artifacts, constitution.md at root, and README.md with clear setup and usage instructions.

### V. Data Model Standardization
Use a simple dataclass for the Task model with the following required fields: id (int), title (str), description (str), completed (bool), priority (str with values "High", "Medium", "Low" with default "Medium"), and tags (list[str] with default empty list). This ensures consistency and type safety across the application.

### VI. In-Memory Data Storage
All data is stored in-memory only for this MVP phase. Use a global list or simple repository class to manage tasks. Persistence will be implemented in future phases.

### VII. CLI Implementation Standard
The command-line interface must be implemented with click for better user experience. If click cannot be added as a dependency, use argparse as a fallback. All CLI commands must be intuitive and well-documented. CLI must support setting priority when adding/updating tasks, adding/removing tags, search command with keyword matching in title/description/tags, filter options in list command (by status, priority, tag), and sort options in list command (by priority, title alphabetically, status).

### VIII. User Interface Requirements
All user-facing output must be clean, formatted tables or numbered lists with clear status indicators. Use [ ] for incomplete tasks and [x] for completed tasks to ensure clear visual representation. Output formatting must clearly show priority and tags in list/view: e.g., [ ] (High) Buy groceries [home, shopping].

### IX. Error Handling Protocol
Implement graceful error handling for all potential failure points: invalid task IDs, empty inputs, command errors, etc. Provide clear, user-friendly error messages that guide users toward resolution.

### X. Minimal Dependencies Approach
Keep external dependencies to a minimum. Only use standard library unless there's a strong justification for adding external dependencies. Click or Rich are allowed if they significantly improve user experience.

### XI. Complete Type Annotation
All code must be 100% type-annotated. This includes function parameters, return types, and variable declarations. Use typing module as needed for complex types.

### XII. PEP8 Compliance with Black Formatting
Follow PEP8 style guidelines with black formatting applied to all Python files. This ensures consistent code style across the project. All code must pass linter checks before merging.

### XIII. Spec-Driven Development Process
All changes must follow the specification → plan → implementation cycle. No code changes without prior specification and planning. This ensures thoughtful development and clear documentation of all features.

### XIV. Testable Design Mindset
Design all components with testing in mind from the beginning. Even if tests aren't written immediately, the architecture must allow for comprehensive testing. Functions should be small and focused to enable unit testing.

### XV. Priority and Tag Management
Priority order for sorting must be High > Medium > Low. Tags are case-insensitive and stored in lowercase internally. Validation must reject invalid priorities and prevent duplicate tags. Search must be case-insensitive and use partial match. Multiple filters can be combined (e.g., show completed high-priority work tasks).

### XVI. Backward Compatibility
Existing tasks (without priority/tags) must display cleanly (show default Medium priority, empty tags). All existing repository methods must continue to work with the updated Task model.

## Additional Constraints

### Technology Stack Requirements
- Python 3.13+ (mandatory)
- UV for package management
- Click or argparse for CLI (with preference for click)
- Standard library for all other functionality unless specifically approved
- Black for code formatting

### Code Quality Standards
- All code must pass type checking with mypy
- All code must pass linting with flake8 or similar
- Functions should be less than 20 lines of code
- Classes should have a single, well-defined responsibility
- All public functions and classes must have docstrings

## Development Workflow

### Code Review Requirements
- All pull requests must be reviewed by at least one other team member
- PRs must reference a specific task or specification
- Code must comply with all constitution principles
- Tests (when they exist) must pass before merging

### Quality Gates
- Code must pass all linters and type checkers
- All functions must have proper type annotations
- New features must have corresponding specifications
- No new technical debt without explicit justification

## Governance

This constitution supersedes all other development practices for this project. Any deviation from these rules requires explicit justification and amendment to this constitution. Amendments must be approved by all core team members and documented with a clear rationale.

All pull requests and code reviews must verify compliance with these principles. Complexity must be justified with clear benefits that outweigh the added maintenance burden.

**Version**: 1.1.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-31

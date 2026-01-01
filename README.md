# Todo App

A simple command-line todo application built with Python 3.13+. This application allows users to manage tasks through a clean CLI interface.

## Features

- Add tasks with title and description
- View all tasks with ID, title, description, and completion status
- Update task details by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- All data stored in-memory only (no persistence)

## Setup

1. Ensure you have Python 3.13+ installed
2. Install UV package manager
3. Create a virtual environment and install dependencies:

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install click  # If using click for CLI
```

4. Run the application:

```bash
uv run src/todo_app/main.py --help
```

## Usage

```bash
# Add a new task
python -m todo_app add "Buy groceries" "Milk, bread, eggs"

# List all tasks
python -m todo_app list

# Update a task (by ID)
python -m todo_app update 1 "Buy groceries" "Milk, bread, eggs, fruits"

# Mark task as complete (by ID)
python -m todo_app complete 1

# Delete a task (by ID)
python -m todo_app delete 1
```

## Project Structure

```
src/todo_app/          # Main application package
├── __init__.py
├── main.py           # Entry point and core logic
├── models.py         # Task data model
├── repository.py     # In-memory storage implementation
├── cli.py            # Command-line interface
└── ...
specs/history/       # All specification artifacts
├── ...
README.md            # This file
```

## Development

This project follows the principles outlined in the [constitution.md](.specify/memory/constitution.md) file. All contributions must adhere to these principles.

### Code Quality

- All code must be 100% type-annotated
- Follow PEP8 style with black formatting
- Write small, focused functions with single responsibility
- Use meaningful names for variables and functions

### Spec-Driven Development

All changes must follow the specification → plan → implementation cycle. Before implementing any feature or fix:

1. Create or update the specification in `specs/history/`
2. Create an implementation plan
3. Execute the implementation following the plan

## Contributing

1. Follow the setup instructions above
2. Create a feature branch from the latest main
3. Make your changes following the constitution principles
4. Submit a pull request with a clear description of your changes
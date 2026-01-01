# Quickstart Guide: Todo App CLI

## Setup

1. Ensure you have Python 3.13+ installed
2. Install UV package manager
3. Clone or download the project
4. Navigate to the project directory

## Installation

```bash
# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies (if any)
uv pip install -e .
```

## Usage

Run the application with:

```bash
python -m src.main
```

Or if you've configured the pyproject.toml properly:

```bash
todo
```

## Main Menu Options

1. **Add Task**: Enter a title and description to create a new task
2. **View Tasks**: Display all tasks in a formatted table
3. **Update Task**: Enter task ID and provide new details
4. **Mark Task as Complete**: Enter task ID to mark as complete
5. **Delete Task**: Enter task ID to delete the task
6. **Exit**: Quit the application

## Examples

- Adding a task: Select "Add Task", enter "Buy groceries" as title and "Milk, bread, eggs" as description
- Viewing tasks: Select "View Tasks" to see all tasks in a table format
- Updating a task: Select "Update Task", enter ID 1, then provide new title/description
- Marking complete: Select "Mark Task as Complete", enter task ID
- Deleting: Select "Delete Task", enter task ID

## Troubleshooting

- If you get a "command not found" error, make sure you've activated the virtual environment
- If the application crashes, check that your Python version is 3.13+
- If tasks aren't persisting, verify that the tasks.json file has proper read/write permissions
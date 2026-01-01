# Data Model: Todo App

## Task Entity

The Task entity represents a single todo item in the application.

**Fields:**
- `id` (int): Unique identifier for the task
- `title` (str): Title of the task (required, non-empty)
- `description` (str): Detailed description of the task (optional)
- `completed` (bool): Completion status of the task (default: False)

**Example:**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, bread, eggs",
  "completed": false
}
```

## TaskRepository

The TaskRepository manages the collection of Task entities and provides methods for CRUD operations.

**Methods:**
- `add_task(title: str, description: str) -> Task`: Creates and adds a new task
- `get_all_tasks() -> List[Task]`: Returns all tasks
- `get_task_by_id(task_id: int) -> Optional[Task]`: Returns a task by its ID or None if not found
- `update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool`: Updates a task's details
- `mark_task_complete(task_id: int) -> bool`: Marks a task as complete
- `mark_task_incomplete(task_id: int) -> bool`: Marks a task as incomplete
- `delete_task(task_id: int) -> bool`: Removes a task from the repository

## JSON Persistence

The TaskRepository persists tasks to a JSON file named `tasks.json` in the application directory.

**File Structure:**
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "completed": false
  },
  {
    "id": 2,
    "title": "Walk the dog",
    "description": "In the park",
    "completed": true
  }
]
```

**Persistence Methods:**
- `load_from_file(filepath: str) -> TaskRepository`: Loads tasks from a JSON file
- `save_to_file(filepath: str) -> None`: Saves tasks to a JSON file
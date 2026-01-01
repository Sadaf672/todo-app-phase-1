# Quickstart Guide for Enhanced Task Model

## Setting up the Enhanced Task Model

After implementing the enhanced task model with priority and tags, follow these steps to get started:

### 1. Creating Tasks with Priority and Tags

```python
from src.todo_app.models import Task, Priority

# Create a new task with priority and tags
task = Task(
    id=1,
    title="Implement user authentication",
    description="Add login and registration functionality",
    completed=False,
    priority=Priority.HIGH,  # Set priority to HIGH
    tags=["backend", "security", "urgent"]  # Add multiple tags
)

# Create a task with default priority and empty tags
simple_task = Task(
    id=2,
    title="Update documentation",
    description="Review and update API documentation",
    completed=False
)
# This will automatically have priority=Priority.MEDIUM and tags=[]
```

### 2. Working with Priority

```python
from src.todo_app.models import Priority

# Check task priority
if task.priority == Priority.HIGH:
    print("This is a high priority task")

# Update task priority
task.priority = Priority.LOW

# Priority comparison (High > Medium > Low)
def sort_by_priority(tasks):
    priority_order = {Priority.HIGH: 3, Priority.MEDIUM: 2, Priority.LOW: 1}
    return sorted(tasks, key=lambda t: priority_order[t.priority], reverse=True)
```

### 3. Working with Tags

```python
# Add tags to a task
task.tags.append("api")
# Note: In future specs, dedicated methods will be added to manage tags properly

# Check if a task has a specific tag
if "urgent" in task.tags:
    print("This task is marked as urgent")

# Find tasks with specific tags
def filter_by_tag(tasks, tag):
    return [task for task in tasks if tag.lower() in [t.lower() for t in task.tags]]
```

### 4. Backward Compatibility

```python
# Existing tasks without priority/tags will work seamlessly
# They will automatically have:
# - priority = Priority.MEDIUM
# - tags = []

# All existing operations (add, update, delete, complete) continue to work
# without any changes to the calling code
```

### 5. Display Format

The enhanced model prepares for future CLI improvements where tasks will be displayed as:
- `[ ] (High) Implement user authentication [backend, security, urgent]`
- `[x] (Medium) Update documentation []`

## Testing the Implementation

```python
# Verify the new fields work correctly
task = Task(
    id=1,
    title="Test task",
    priority=Priority.HIGH,
    tags=["test", "important"]
)

assert task.priority == Priority.HIGH
assert "test" in task.tags
assert len(task.tags) == 2  # tags are stored in lowercase

# Verify backward compatibility
simple_task = Task(id=2, title="Simple task")
assert simple_task.priority == Priority.MEDIUM
assert simple_task.tags == []
```

## Next Steps

This model enhancement prepares the foundation for:
- CLI commands to set priority and tags (Spec 004)
- Search functionality by keyword in title, description, and tags
- Filter functionality by status, priority, or tags
- Sort functionality by priority, title, or completion status
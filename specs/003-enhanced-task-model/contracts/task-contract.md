# API Contracts for Enhanced Task Model

## Task Data Contract

### Task Object Structure
```json
{
  "id": {
    "type": "integer",
    "required": true,
    "description": "Unique identifier for the task"
  },
  "title": {
    "type": "string",
    "required": true,
    "description": "Title of the task"
  },
  "description": {
    "type": "string",
    "required": false,
    "default": "",
    "description": "Detailed description of the task"
  },
  "completed": {
    "type": "boolean",
    "required": true,
    "default": false,
    "description": "Whether the task is completed"
  },
  "priority": {
    "type": "string",
    "required": true,
    "enum": ["High", "Medium", "Low"],
    "default": "Medium",
    "description": "Priority level of the task"
  },
  "tags": {
    "type": "array",
    "items": {
      "type": "string"
    },
    "required": true,
    "default": [],
    "description": "List of tags associated with the task"
  }
}
```

### Priority Enum Values
- "High": High priority tasks
- "Medium": Medium priority tasks (default)
- "Low": Low priority tasks

### Tag Constraints
- Tags must be stored in lowercase
- Tags should not be empty strings
- Duplicate tags (case-insensitive) should be prevented
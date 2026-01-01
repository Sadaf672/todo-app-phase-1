# Data Model for Enhanced Task Model with Priority and Tags

## Task Entity

### Fields
- **id**: int - Unique identifier for the task
- **title**: str - Title/description of the task
- **description**: str - Detailed description of the task (optional)
- **completed**: bool - Whether the task is completed
- **priority**: Priority (Enum) - Priority level of the task with values: HIGH, MEDIUM, LOW
- **tags**: list[str] - List of tags associated with the task, stored in lowercase

### Relationships
- No relationships with other entities

### Validation Rules
- priority must be one of the Priority enum values
- tags must be stored in lowercase
- tags should not contain duplicates (case-insensitive)
- tags should not contain empty strings or only whitespace

### State Transitions
- completed: False → True (when task is marked complete)
- priority: Can be updated from any Priority value to any other Priority value
- tags: Can be added, removed, or modified

## Priority Enum

### Values
- **HIGH**: "High" - High priority tasks
- **MEDIUM**: "Medium" - Medium priority tasks (default)
- **LOW**: "Low" - Low priority tasks

### Constraints
- Only these three values are allowed
- Default value for new tasks is MEDIUM
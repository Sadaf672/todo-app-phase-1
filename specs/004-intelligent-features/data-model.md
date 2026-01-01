# Data Model: Intelligent Features - Recurring Tasks and Time-based Notifications

## Updated Task Entity

The Task dataclass needs to be extended to support recurring tasks and due dates:

```python
from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: str = "Medium"  # "High", "Medium", "Low"
    tags: List[str] = None
    # New fields for intelligent features
    isRecurring: bool = False
    frequency: Optional[str] = None  # "daily", "weekly", "monthly"
    dueDate: Optional[datetime] = None
    baseDate: Optional[datetime] = None  # Original creation date for recurring calculations
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError("Priority must be 'High', 'Medium', or 'Low'")
        if self.frequency and self.frequency not in ["daily", "weekly", "monthly"]:
            raise ValueError("Frequency must be 'daily', 'weekly', or 'monthly'")
```

## Validation Rules

1. **Priority Validation**: Priority must be one of "High", "Medium", or "Low" with default "Medium"
2. **Frequency Validation**: If present, frequency must be one of "daily", "weekly", or "monthly"
3. **Recurring Task Validation**: If isRecurring is True, frequency must be specified
4. **Tag Validation**: Tags must be case-insensitive and stored in lowercase internally
5. **Due Date Validation**: If present, dueDate must be a valid datetime object

## State Transitions

### For Recurring Tasks
- When `completed` changes from `False` to `True`:
  - If `isRecurring` is `True`:
    - Create a new Task with the same properties
    - Calculate the next due date based on the frequency
    - Set the new task's `completed` to `False`
    - Add the new task to the task repository
  - If `isRecurring` is `False`:
    - Update the task as normal

### For Due Dates
- When `dueDate` is set:
  - The task enters a "scheduled" state
  - The notification service will check for this task during its periodic checks
- When `completed` is set to `True`:
  - The task exits the "scheduled" state
  - Any pending notifications for this task are canceled

## Backward Compatibility

- Existing tasks without the new fields will have default values:
  - `isRecurring`: False
  - `frequency`: None
  - `dueDate`: None
  - `baseDate`: None
- All existing functionality remains unchanged for non-recurring tasks
- The Task repository will continue to work with both old and new task formats

## Relationships

- No new relationships are introduced
- The Task entity remains self-contained
- The recurring task functionality creates new Task instances based on existing ones
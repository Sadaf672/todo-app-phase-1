"""
Data models for the Todo App.

This module defines the Task dataclass and TaskRepository with JSON persistence.
"""
from dataclasses import dataclass, asdict, field
from datetime import datetime
from enum import Enum
import json
import os
import re
from typing import List, Optional


class Priority(Enum):
    """Priority levels for tasks."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


@dataclass
class Task:
    """Represents a todo item with id, title, description, completion status, priority, tags, and intelligent features."""
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: Priority = Priority.MEDIUM
    tags: List[str] = field(default_factory=list)
    # New fields for intelligent features
    isRecurring: bool = False
    frequency: Optional[str] = None  # "daily", "weekly", "monthly"
    dueDate: Optional[datetime] = None
    dueTime: Optional[str] = None  # Format: "HH:MM"
    baseDate: Optional[datetime] = None  # Original creation date for recurring calculations

    def __post_init__(self):
        """Validate the task after initialization."""
        # Validate priority
        if not isinstance(self.priority, Priority):
            try:
                self.priority = Priority(self.priority)
            except ValueError:
                self.priority = Priority.MEDIUM

        # Normalize and validate tags
        if self.tags:
            # Convert to lowercase and remove duplicates while preserving order
            seen = set()
            normalized_tags = []
            for tag in self.tags:
                if isinstance(tag, str):
                    normalized_tag = tag.strip().lower()
                    if normalized_tag and normalized_tag not in seen:
                        normalized_tags.append(normalized_tag)
                        seen.add(normalized_tag)
            self.tags = normalized_tags

        # Validate frequency if present
        if self.frequency and self.frequency not in ["daily", "weekly", "monthly"]:
            raise ValueError("Frequency must be 'daily', 'weekly', or 'monthly'")

        # Validate isRecurring and frequency relationship
        if self.isRecurring and not self.frequency:
            raise ValueError("Frequency must be specified for recurring tasks")

        # Validate dueTime format if present
        if self.dueTime:
            # Check if dueTime matches HH:MM format
            if not re.match(r'^([0-1]?[0-9]|2[0-3]):[0-5][0-9]$', self.dueTime):
                raise ValueError("dueTime must be in HH:MM format")


class TaskRepository:
    """Manages tasks in memory with JSON file persistence."""
    
    def __init__(self, filepath: str = "tasks.json"):
        self._tasks: List[Task] = []
        self._next_id = 1
        self._filepath = filepath
        self.load_from_file()
    
    def add_task(self, title: str, description: str, priority: Priority = Priority.MEDIUM, tags: List[str] = None,
                 isRecurring: bool = False, frequency: Optional[str] = None, dueDate: Optional[datetime] = None, dueTime: Optional[str] = None) -> Task:
        """Add a new task with the given title and description."""
        if tags is None:
            tags = []
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
            priority=priority,
            tags=tags,
            isRecurring=isRecurring,
            frequency=frequency,
            dueDate=dueDate,
            dueTime=dueTime,
            baseDate=datetime.now() if isRecurring else None
        )
        self._tasks.append(task)
        self._next_id += 1
        self._update_next_id()
        self.save_to_file()
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """Return all tasks."""
        return self._tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Return the task with the given ID, or None if not found."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                    priority: Optional[Priority] = None, tags: Optional[List[str]] = None) -> bool:
        """Update the task with the given ID. Returns True if successful."""
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if priority is not None:
            task.priority = priority
        if tags is not None:
            task.tags = tags

        self.save_to_file()
        return True
    
    def mark_task_complete(self, task_id: int) -> bool:
        """Mark the task with the given ID as complete. Returns True if successful."""
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.completed = True

        # Handle recurring tasks: create a new instance if the task is recurring
        if task.isRecurring and task.frequency:
            from .services.recurring_service import create_next_recurring_task
            new_task = create_next_recurring_task(task, self._next_id)
            if new_task:
                self._tasks.append(new_task)
                self._next_id = max(self._next_id, new_task.id + 1)

        self.save_to_file()
        return True
    
    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark the task with the given ID as incomplete. Returns True if successful."""
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.completed = False
        self.save_to_file()
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """Delete the task with the given ID. Returns True if successful."""
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        self._tasks.remove(task)
        self.save_to_file()
        return True
    
    def _update_next_id(self):
        """Update the next available ID based on the highest ID in the list."""
        if self._tasks:
            self._next_id = max(task.id for task in self._tasks) + 1
        else:
            self._next_id = 1
    
    def save_to_file(self):
        """Save tasks to the JSON file."""
        # Convert tasks to dictionaries, handling the enum and datetime properly
        tasks_dict = []
        for task in self._tasks:
            task_dict = asdict(task)
            # Convert enum to its value for JSON serialization
            task_dict['priority'] = task.priority.value

            # Convert datetime objects to ISO format strings for JSON serialization
            if task.dueDate:
                task_dict['dueDate'] = task.dueDate.isoformat()
            if task.baseDate:
                task_dict['baseDate'] = task.baseDate.isoformat()
            # dueTime is already a string, so no conversion needed

            tasks_dict.append(task_dict)

        with open(self._filepath, 'w', encoding='utf-8') as f:
            json.dump(tasks_dict, f, indent=2)

    def load_from_file(self):
        """Load tasks from the JSON file."""
        if os.path.exists(self._filepath):
            try:
                with open(self._filepath, 'r', encoding='utf-8') as f:
                    tasks_data = json.load(f)
                    self._tasks = []
                    for task_data in tasks_data:
                        # Handle backward compatibility for tasks without priority/tags
                        if 'priority' not in task_data:
                            task_data['priority'] = Priority.MEDIUM
                        elif isinstance(task_data['priority'], str):
                            # Convert string to enum value
                            try:
                                task_data['priority'] = Priority(task_data['priority'])
                            except ValueError:
                                task_data['priority'] = Priority.MEDIUM
                        else:
                            # If it's already an enum, keep as is
                            pass

                        if 'tags' not in task_data:
                            task_data['tags'] = []

                        # Handle backward compatibility for new fields
                        if 'isRecurring' not in task_data:
                            task_data['isRecurring'] = False
                        if 'frequency' not in task_data:
                            task_data['frequency'] = None
                        if 'dueDate' not in task_data or task_data['dueDate'] is None:
                            task_data['dueDate'] = None
                        else:
                            # Convert ISO format string back to datetime object
                            task_data['dueDate'] = datetime.fromisoformat(task_data['dueDate'])
                        if 'dueTime' not in task_data:
                            task_data['dueTime'] = None
                        # dueTime is already a string, so no conversion needed
                        if 'baseDate' not in task_data or task_data['baseDate'] is None:
                            task_data['baseDate'] = None
                        else:
                            # Convert ISO format string back to datetime object
                            task_data['baseDate'] = datetime.fromisoformat(task_data['baseDate'])

                        self._tasks.append(Task(**task_data))
                    self._update_next_id()
            except (json.JSONDecodeError, KeyError, TypeError, ValueError):
                # If there's an error loading the file, start with empty list
                self._tasks = []
                self._update_next_id()
        else:
            # If file doesn't exist, start with empty list
            self._tasks = []
            self._update_next_id()
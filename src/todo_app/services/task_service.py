"""
Service layer for task operations.

This module provides business logic for task management,
including recurring task handling when tasks are completed.
"""
from typing import Optional
from .models import Task, TaskRepository, Priority
from datetime import datetime


class TaskService:
    """Service class for handling task business logic."""
    
    def __init__(self, repository: TaskRepository):
        self.repository = repository
    
    def add_task(
        self, 
        title: str, 
        description: str = "", 
        priority: Priority = Priority.MEDIUM, 
        tags: Optional[list] = None,
        isRecurring: bool = False,
        frequency: Optional[str] = None,
        dueDate: Optional[datetime] = None
    ) -> Optional[Task]:
        """
        Add a new task with the given parameters.
        
        Args:
            title: Task title
            description: Task description
            priority: Task priority
            tags: List of tags
            isRecurring: Whether the task is recurring
            frequency: Recurrence frequency ('daily', 'weekly', 'monthly')
            dueDate: Due date for the task
            
        Returns:
            The created Task object or None if creation failed
        """
        if tags is None:
            tags = []
        
        # Validate frequency if task is recurring
        if isRecurring and not frequency:
            raise ValueError("Frequency must be specified for recurring tasks")
        
        if isRecurring and frequency not in ["daily", "weekly", "monthly"]:
            raise ValueError("Frequency must be 'daily', 'weekly', or 'monthly'")
        
        return self.repository.add_task(
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            isRecurring=isRecurring,
            frequency=frequency,
            dueDate=dueDate
        )
    
    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as complete, handling recurring tasks appropriately.
        
        Args:
            task_id: ID of the task to complete
            
        Returns:
            True if successful, False otherwise
        """
        return self.repository.mark_task_complete(task_id)
    
    def get_all_tasks(self):
        """Get all tasks from the repository."""
        return self.repository.get_all_tasks()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id: ID of the task to retrieve
            
        Returns:
            The Task object or None if not found
        """
        return self.repository.get_task_by_id(task_id)
    
    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        tags: Optional[list] = None,
        isRecurring: Optional[bool] = None,
        frequency: Optional[str] = None,
        dueDate: Optional[datetime] = None
    ) -> bool:
        """
        Update a task with the given parameters.
        
        Args:
            task_id: ID of the task to update
            title: New title
            description: New description
            priority: New priority
            tags: New tags
            isRecurring: New recurring status
            frequency: New frequency
            dueDate: New due date
            
        Returns:
            True if successful, False otherwise
        """
        # Get the existing task to check if it's recurring
        existing_task = self.get_task_by_id(task_id)
        if not existing_task:
            return False
        
        # If updating to be recurring, validate frequency
        if (isRecurring or (isRecurring is None and existing_task.isRecurring)) and frequency is None:
            if not existing_task.frequency:
                raise ValueError("Frequency must be specified for recurring tasks")
        
        # Prepare update data
        update_data = {}
        if title is not None:
            update_data['title'] = title
        if description is not None:
            update_data['description'] = description
        if priority is not None:
            update_data['priority'] = priority
        if tags is not None:
            update_data['tags'] = tags
        if isRecurring is not None:
            update_data['isRecurring'] = isRecurring
        if frequency is not None:
            update_data['frequency'] = frequency
        if dueDate is not None:
            update_data['dueDate'] = dueDate
        
        # Update the task in the repository
        return self.repository.update_task(
            task_id,
            title=update_data.get('title'),
            description=update_data.get('description'),
            priority=update_data.get('priority'),
            tags=update_data.get('tags')
        )
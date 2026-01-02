"""
Service for handling recurring tasks functionality.

This module provides functions for creating recurring tasks and calculating
the next due date based on the recurrence frequency.
"""
from datetime import datetime, timedelta
from typing import Optional
from ..models import Task


def create_next_recurring_task(original_task: Task, next_id: int) -> Optional[Task]:
    """
    Create the next instance of a recurring task based on the original task's frequency.
    
    Args:
        original_task: The completed recurring task
        next_id: The ID to assign to the new task
        
    Returns:
        A new Task instance with updated due date, or None if creation fails
    """
    if not original_task.isRecurring or not original_task.frequency:
        return None
    
    # Calculate the next due date based on the frequency
    next_due_date = calculate_next_due_date(
        original_task.dueDate or original_task.baseDate or datetime.now(),
        original_task.frequency
    )
    
    # Create a new task with the same properties but reset to incomplete
    new_task = Task(
        id=next_id,
        title=original_task.title,
        description=original_task.description,
        completed=False,
        priority=original_task.priority,
        tags=original_task.tags,
        isRecurring=original_task.isRecurring,
        frequency=original_task.frequency,
        dueDate=next_due_date,
        baseDate=original_task.baseDate
    )
    
    return new_task


def calculate_next_due_date(current_due_date: datetime, frequency: str) -> datetime:
    """
    Calculate the next due date based on the current due date and frequency.
    
    Args:
        current_due_date: The current due date
        frequency: The recurrence frequency ('daily', 'weekly', 'monthly')
        
    Returns:
        The calculated next due date
    """
    if frequency == "daily":
        return current_due_date + timedelta(days=1)
    elif frequency == "weekly":
        return current_due_date + timedelta(weeks=1)
    elif frequency == "monthly":
        # Calculate next month, handling month-end edge cases
        return calculate_next_month_date(current_due_date)
    else:
        # Default to daily if frequency is invalid
        return current_due_date + timedelta(days=1)


def calculate_next_month_date(current_date: datetime) -> datetime:
    """
    Calculate the next month's date, handling month-end edge cases.
    
    For example, if the current date is January 31st, the next month
    should be February 28th (or 29th in leap years), not March 3rd.
    
    Args:
        current_date: The current date
        
    Returns:
        The calculated next month's date
    """
    year = current_date.year
    month = current_date.month
    day = current_date.day
    
    # Calculate next month
    if month == 12:
        next_year = year + 1
        next_month = 1
    else:
        next_year = year
        next_month = month + 1
    
    # Handle month-end edge cases
    # Try to create the same day in the next month
    try:
        next_date = current_date.replace(year=next_year, month=next_month, day=day)
    except ValueError:
        # If the day doesn't exist in the next month (e.g., Jan 31 -> Feb 31),
        # set to the last day of the next month
        if next_month == 2:  # February
            if (next_year % 4 == 0 and next_year % 100 != 0) or (next_year % 400 == 0):
                # Leap year
                next_date = current_date.replace(year=next_year, month=next_month, day=29)
            else:
                # Non-leap year
                next_date = current_date.replace(year=next_year, month=next_month, day=28)
        elif next_month in [4, 6, 9, 11]:  # April, June, September, November (30 days)
            next_date = current_date.replace(year=next_year, month=next_month, day=30)
        else:  # All other months have 31 days
            next_date = current_date.replace(year=next_year, month=next_month, day=30)
    
    return next_date
"""
UI components for the Todo App.

This module contains UI-related functions for displaying tasks with visual indicators.
"""
from typing import List
from ..models import Task


def display_task_with_overdue_indicator(task: Task) -> str:
    """
    Format a task for display with overdue indicators.
    
    Args:
        task: The task to format
        
    Returns:
        Formatted string representation of the task
    """
    from ..lib.datetime_utils import is_overdue, format_datetime_for_display
    
    status = "[x]" if task.completed else "[ ]"
    priority = f"({task.priority.value})"
    tags_str = f"[{', '.join(task.tags)}]" if task.tags else "[]"
    
    # Check if task is overdue and add indicator
    due_date_str = format_datetime_for_display(task.dueDate) if task.dueDate else "None"
    if task.dueDate and not task.completed and is_overdue(task.dueDate):
        due_date_str = f"OVERDUE: {due_date_str}"
    
    recurring_str = f"{task.frequency}" if task.isRecurring else "No"
    
    return f"{task.id:<4} {status:<8} {priority:<10} {tags_str:<15} {due_date_str:<18} {recurring_str:<12}"


def display_tasks_list(tasks: List[Task]) -> None:
    """
    Display a list of tasks with proper formatting and overdue indicators.
    
    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        print("No tasks to display.")
        return

    # Print table header
    print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<15} {'Due Date':<18} {'Recurring':<12} {'Title':<20} {'Description':<30}")
    print("-" * 120)

    for task in tasks:
        # Format the basic task info
        task_info = display_task_with_overdue_indicator(task)
        
        # Add title and description
        title = task.title[:17] + "..." if len(task.title) > 20 else task.title
        description = task.description[:27] + "..." if len(task.description) > 30 else task.description
        
        print(f"{task_info} {title:<20} {description:<30}")
"""
Service for handling notifications functionality.

This module provides functions for checking due tasks and sending notifications.
"""
import threading
import time
from datetime import datetime
from typing import List, Callable
from ..models import Task


class NotificationService:
    """
    Service for handling task notifications.
    
    This service runs a background thread that periodically checks for tasks
    that are due or overdue and triggers notifications.
    """
    
    def __init__(self, task_repository, check_interval: int = 60):
        """
        Initialize the notification service.
        
        Args:
            task_repository: The task repository to check for due tasks
            check_interval: Interval in seconds between checks (default: 60)
        """
        self.task_repository = task_repository
        self.check_interval = check_interval
        self.is_running = False
        self.notification_thread = None
        self.notification_callback: Callable[[Task], None] = self.default_notification_handler
        
    def set_notification_handler(self, handler: Callable[[Task], None]):
        """
        Set a custom notification handler function.
        
        Args:
            handler: A function that takes a Task and handles the notification
        """
        self.notification_callback = handler
        
    def default_notification_handler(self, task: Task):
        """
        Default notification handler that prints to console.
        
        Args:
            task: The task that is due
        """
        print(f"NOTIFICATION: Task '{task.title}' is due!")
        
    def start(self):
        """Start the notification checking service."""
        if self.is_running:
            return
            
        self.is_running = True
        self.notification_thread = threading.Thread(target=self._check_notifications, daemon=True)
        self.notification_thread.start()
        
    def stop(self):
        """Stop the notification checking service."""
        self.is_running = False
        if self.notification_thread:
            self.notification_thread.join()
            
    def _check_notifications(self):
        """Background thread function that checks for due tasks."""
        while self.is_running:
            try:
                self._check_due_tasks()
                time.sleep(self.check_interval)
            except Exception as e:
                print(f"Error in notification service: {e}")
                
    def _check_due_tasks(self):
        """Check for tasks that are due or overdue."""
        all_tasks = self.task_repository.get_all_tasks()

        # Get current time for comparison
        now = datetime.now()

        for task in all_tasks:
            # Check if task has a due date and is not completed
            if task.dueDate and not task.completed:
                # Check if the task is due (due date is now or in the past)
                if task.dueDate <= now:
                    # Trigger notification
                    self.notification_callback(task)

            # Check for tasks with due time matching current system time
            if task.dueTime and not task.completed:
                # Parse the due time
                try:
                    due_time_parts = task.dueTime.split(':')
                    due_hour = int(due_time_parts[0])
                    due_minute = int(due_time_parts[1])

                    # Check if the current time matches the task's due time
                    if now.hour == due_hour and now.minute == due_minute:
                        # Check if it's the same day or the due date is today
                        if task.dueDate is None or task.dueDate.date() == now.date():
                            # Trigger notification for time-based reminder
                            print(f"ALARM/NOTIFICATION: Task '{task.title}' is due at {task.dueTime}!")
                except (ValueError, IndexError):
                    # If there's an error parsing the time, skip this task
                    continue
                    
    def get_overdue_tasks(self) -> List[Task]:
        """
        Get a list of tasks that are overdue.
        
        Returns:
            List of overdue tasks
        """
        all_tasks = self.task_repository.get_all_tasks()
        now = datetime.now()
        
        overdue_tasks = []
        for task in all_tasks:
            if task.dueDate and not task.completed and task.dueDate <= now:
                overdue_tasks.append(task)
                
        return overdue_tasks
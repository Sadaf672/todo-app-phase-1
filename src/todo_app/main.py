"""
Todo App - Interactive CLI Menu Interface

This module implements an interactive command-line interface for managing tasks.
The app provides a menu with 7 options:
1. Add Task (Input: Title and Description)
2. View Tasks (Display in a table format)
3. Update Task (Input: ID, then new details)
4. Mark Task as Complete (Input: ID)
5. Delete Task (Input: ID)
6. Search Tasks (Input: keyword to search)
7. Filter Tasks (Input: filter criteria)
8. Sort Tasks (Input: sort criteria)
9. Exit
"""
import sys
from typing import List
from .models import Task, TaskRepository, Priority
from .services.notification_service import NotificationService
from .cli import (
    display_menu, get_user_choice, add_task, add_recurring_task, view_tasks, view_reminders,
    update_task, mark_task_complete, delete_task, search_tasks,
    filter_tasks, sort_tasks
)


class TodoApp:
    """Main application class for the Todo CLI interface."""

    def __init__(self, repository: TaskRepository):
        self.repository = repository
        self.notification_service = NotificationService(self.repository)

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo App!")
        print("Notification service started...")

        # Start the notification service
        self.notification_service.start()
        print("Background notification checking is active (every 60 seconds)")

        while True:
            display_menu()
            choice = get_user_choice()

            if choice == 1:
                add_task(self.repository)
            elif choice == 2:
                add_recurring_task(self.repository)
            elif choice == 3:
                view_tasks(self.repository)
            elif choice == 4:
                view_reminders(self.repository)
            elif choice == 5:
                update_task(self.repository)
            elif choice == 6:
                mark_task_complete(self.repository)
            elif choice == 7:
                delete_task(self.repository)
            elif choice == 8:
                search_tasks(self.repository)
            elif choice == 9:
                filter_tasks(self.repository)
            elif choice == 10:
                sort_tasks(self.repository)
            elif choice == 11:
                print("Goodbye!")
                # Stop the notification service before exiting
                self.notification_service.stop()
                print("Notification service stopped.")
                sys.exit(0)


def main():
    """Main entry point for the application."""
    # Create repository instance (loads from file automatically)
    repository = TaskRepository()
    
    # Create and run the app
    app = TodoApp(repository)
    app.run()


if __name__ == "__main__":
    main()
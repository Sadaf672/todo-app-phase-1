"""
Todo App - Interactive CLI Menu Interface

This module implements an interactive command-line interface for managing tasks.
The app provides a menu with 9 options:
1. Add Task (Input: Title, Description, Priority, Tags)
2. View Tasks (Display in a table format with Priority and Tags columns)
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
from todo_app.models import Task, TaskRepository, Priority
from todo_app.cli import (
    display_menu, get_user_choice, add_task, view_tasks,
    update_task, mark_task_complete, delete_task, search_tasks,
    filter_tasks, sort_tasks
)


class TodoApp:
    """Main application class for the Todo CLI interface."""

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo App!")

        while True:
            display_menu()
            choice = get_user_choice()

            if choice == 1:
                add_task(self.repository)
            elif choice == 2:
                view_tasks(self.repository)
            elif choice == 3:
                update_task(self.repository)
            elif choice == 4:
                mark_task_complete(self.repository)
            elif choice == 5:
                delete_task(self.repository)
            elif choice == 6:
                search_tasks(self.repository)
            elif choice == 7:
                filter_tasks(self.repository)
            elif choice == 8:
                sort_tasks(self.repository)
            elif choice == 9:
                print("Goodbye!")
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
"""
CLI interface for the Todo App.

This module contains command handler functions for the menu interface.
"""
from typing import Optional
from .models import TaskRepository


def display_menu():
    """Display the main menu options."""
    print("\n--- Todo App ---")
    print("1. Add Task")
    print("2. Add Recurring Task")
    print("3. View Tasks")
    print("4. View Reminders")
    print("5. Update Task")
    print("6. Mark Task as Complete")
    print("7. Delete Task")
    print("8. Search Tasks")
    print("9. Filter Tasks")
    print("10. Sort Tasks")
    print("11. Exit")
    print()


def get_user_choice() -> int:
    """Get and validate user choice from the menu."""
    while True:
        try:
            choice = int(input("Select an option (1-11): "))
            if 1 <= choice <= 11:
                return choice
            else:
                print("Please enter a number between 1 and 11.")
        except ValueError:
            print("Please enter a valid number.")


def add_task(repository: TaskRepository):
    """Handle adding a new task."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Title cannot be empty.")
        return

    description = input("Enter task description: ").strip()

    # Get priority
    print("Select priority level:")
    print("1. High")
    print("2. Medium (default)")
    print("3. Low")
    priority_choice = input("Enter choice (1-3, default 2): ").strip()

    from .models import Priority
    if priority_choice == "1":
        priority = Priority.HIGH
    elif priority_choice == "3":
        priority = Priority.LOW
    else:  # Default to Medium
        priority = Priority.MEDIUM

    # Get tags
    tags_input = input("Enter tags (comma-separated, optional): ").strip()
    tags = []
    if tags_input:
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    # Get due date
    due_date_input = input("Enter Due Date (YYYY-MM-DD HH:MM, optional): ").strip()
    due_date = None
    if due_date_input:
        from .lib.datetime_utils import parse_datetime_string
        due_date = parse_datetime_string(due_date_input)
        if not due_date:
            print("Invalid date format. Task will be created without due date.")

    # Get due time
    due_time_input = input("Enter Due Time (HH:MM, optional): ").strip()
    due_time = None
    if due_time_input:
        # Validate time format
        import re
        if re.match(r'^([0-1]?[0-9]|2[0-3]):[0-5][0-9]$', due_time_input):
            due_time = due_time_input
        else:
            print("Invalid time format. Task will be created without due time.")

    # Get recurring task options
    is_recurring_input = input("Is this a recurring task? (y/n): ").strip().lower()
    is_recurring = is_recurring_input == 'y'

    frequency = None
    if is_recurring:
        print("If yes, select frequency: [1] Daily, [2] Weekly, [3] Monthly")
        frequency_choice = input("Enter choice (1-3): ").strip()

        frequency_map = {"1": "daily", "2": "weekly", "3": "monthly"}
        if frequency_choice in frequency_map:
            frequency = frequency_map[frequency_choice]
        else:
            print("Invalid choice. Creating as non-recurring task.")
            is_recurring = False

    # Add task with new parameters
    task = repository.add_task(
        title=title,
        description=description,
        priority=priority,
        tags=tags,
        isRecurring=is_recurring,
        frequency=frequency,
        dueDate=due_date,
        dueTime=due_time
    )
    recurring_info = f", Recurring: {frequency}" if is_recurring else ""
    due_date_info = f", Due: {due_date.strftime('%Y-%m-%d %H:%M') if due_date else 'None'}"
    due_time_info = f", Time: {due_time}" if due_time else ""
    print(f"Task added with ID {task.id} (Priority: {task.priority.value}, Tags: {task.tags}{recurring_info}{due_date_info}{due_time_info})")


def add_recurring_task(repository: TaskRepository):
    """Handle adding a new recurring task."""
    print("\n--- Add Recurring Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Title cannot be empty.")
        return

    description = input("Enter task description: ").strip()

    # Get priority
    print("Select priority level:")
    print("1. High")
    print("2. Medium (default)")
    print("3. Low")
    priority_choice = input("Enter choice (1-3, default 2): ").strip()

    from .models import Priority
    if priority_choice == "1":
        priority = Priority.HIGH
    elif priority_choice == "3":
        priority = Priority.LOW
    else:  # Default to Medium
        priority = Priority.MEDIUM

    # Get tags
    tags_input = input("Enter tags (comma-separated, optional): ").strip()
    tags = []
    if tags_input:
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    # Get due date
    due_date_input = input("Enter Due Date (YYYY-MM-DD HH:MM, optional): ").strip()
    due_date = None
    if due_date_input:
        from .lib.datetime_utils import parse_datetime_string
        due_date = parse_datetime_string(due_date_input)
        if not due_date:
            print("Invalid date format. Task will be created without due date.")

    # Get due time
    due_time_input = input("Enter Due Time (HH:MM, optional): ").strip()
    due_time = None
    if due_time_input:
        # Validate time format
        import re
        if re.match(r'^([0-1]?[0-9]|2[0-3]):[0-5][0-9]$', due_time_input):
            due_time = due_time_input
        else:
            print("Invalid time format. Task will be created without due time.")

    # Get frequency
    print("Select frequency: [1] Daily, [2] Weekly, [3] Monthly")
    frequency_choice = input("Enter choice (1-3): ").strip()

    frequency_map = {"1": "daily", "2": "weekly", "3": "monthly"}
    if frequency_choice in frequency_map:
        frequency = frequency_map[frequency_choice]
    else:
        print("Invalid choice. Creating as non-recurring task.")
        frequency = None

    # Add task with recurring parameters
    task = repository.add_task(
        title=title,
        description=description,
        priority=priority,
        tags=tags,
        isRecurring=True,
        frequency=frequency,
        dueDate=due_date,
        dueTime=due_time
    )
    due_date_info = f", Due: {due_date.strftime('%Y-%m-%d %H:%M') if due_date else 'None'}"
    due_time_info = f", Time: {due_time}" if due_time else ""
    print(f"Recurring task added with ID {task.id} (Priority: {task.priority.value}, Tags: {task.tags}, Recurring: {frequency}{due_date_info}{due_time_info})")


def view_tasks(repository: TaskRepository):
    """Display all tasks in a formatted table."""
    print("\n--- All Tasks ---")
    tasks = repository.get_all_tasks()

    if not tasks:
        print("No tasks yet. Add one!")
        return

    # Print table header
    print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<15} {'Due Date':<18} {'Due Time':<12} {'Title':<25} {'Description':<30}")
    print("-" * 112)

    # Print each task
    from .lib.datetime_utils import format_datetime_for_display, is_overdue
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        priority = f"({task.priority.value})"
        tags_str = f"[{', '.join(task.tags)}]" if task.tags else "[]"
        due_date_str = format_datetime_for_display(task.dueDate) if task.dueDate else "None"
        due_time_str = task.dueTime if task.dueTime else "None"

        # Check if task is overdue and style accordingly
        if task.dueDate and not task.completed and is_overdue(task.dueDate):
            due_date_str = f"[OVERDUE] {due_date_str}"

        # Add recurring indicator to title
        recurring_indicator = " [R]" if task.isRecurring else ""
        title_with_indicator = f"{task.title}{recurring_indicator}"

        title = title_with_indicator[:22] + "..." if len(title_with_indicator) > 25 else title_with_indicator
        description = task.description[:27] + "..." if len(task.description) > 30 else task.description
        print(f"{task.id:<4} {status:<8} {priority:<10} {tags_str:<15} {due_date_str:<18} {due_time_str:<12} {title:<25} {description:<30}")


def view_reminders(repository: TaskRepository):
    """Display tasks that have due times set."""
    print("\n--- Task Reminders ---")
    tasks = repository.get_all_tasks()

    # Filter tasks that have due times
    tasks_with_reminders = [task for task in tasks if task.dueTime]

    if not tasks_with_reminders:
        print("No tasks with reminders set.")
        return

    # Print table header
    print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<15} {'Due Date':<18} {'Due Time':<12} {'Title':<25} {'Description':<30}")
    print("-" * 112)

    # Print each task with reminders
    from .lib.datetime_utils import format_datetime_for_display, is_overdue
    for task in tasks_with_reminders:
        status = "[x]" if task.completed else "[ ]"
        priority = f"({task.priority.value})"
        tags_str = f"[{', '.join(task.tags)}]" if task.tags else "[]"
        due_date_str = format_datetime_for_display(task.dueDate) if task.dueDate else "None"
        due_time_str = task.dueTime if task.dueTime else "None"

        # Check if task is overdue and style accordingly
        if task.dueDate and not task.completed and is_overdue(task.dueDate):
            due_date_str = f"[OVERDUE] {due_date_str}"

        # Add recurring indicator to title
        recurring_indicator = " [R]" if task.isRecurring else ""
        title_with_indicator = f"{task.title}{recurring_indicator}"

        title = title_with_indicator[:22] + "..." if len(title_with_indicator) > 25 else title_with_indicator
        description = task.description[:27] + "..." if len(task.description) > 30 else task.description
        print(f"{task.id:<4} {status:<8} {priority:<10} {tags_str:<15} {due_date_str:<18} {due_time_str:<12} {title:<25} {description:<30}")


def update_task(repository: TaskRepository):
    """Handle updating an existing task."""
    print("\n--- Update Task ---")

    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
        return

    task = repository.get_task_by_id(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current title: {task.title}")
    new_title = input("Enter new title (or press Enter to keep current): ").strip()
    if new_title == "":
        new_title = None

    print(f"Current description: {task.description}")
    new_description = input("Enter new description (or press Enter to keep current): ").strip()
    if new_description == "":
        new_description = None

    print(f"Current priority: {task.priority.value}")
    print("Select new priority level (or press Enter to keep current):")
    print("1. High")
    print("2. Medium")
    print("3. Low")
    priority_choice = input("Enter choice (1-3, or press Enter to keep current): ").strip()

    from .models import Priority
    if priority_choice == "1":
        new_priority = Priority.HIGH
    elif priority_choice == "2":
        new_priority = Priority.MEDIUM
    elif priority_choice == "3":
        new_priority = Priority.LOW
    elif priority_choice == "":
        new_priority = None  # Keep current priority
    else:
        new_priority = None  # Invalid input, keep current priority

    print(f"Current tags: {', '.join(task.tags) if task.tags else 'None'}")
    tags_input = input("Enter new tags (comma-separated, or press Enter to keep current): ").strip()
    if tags_input == "":
        new_tags = None  # Keep current tags
    else:
        new_tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    # Update due date
    print(f"Current due date: {task.dueDate.strftime('%Y-%m-%d %H:%M') if task.dueDate else 'None'}")
    due_date_input = input("Enter new due date (YYYY-MM-DDTHH:MM:SS format, or press Enter to keep current): ").strip()
    if due_date_input == "":
        new_due_date = None  # Keep current due date
    else:
        from .lib.datetime_utils import parse_datetime_string
        new_due_date = parse_datetime_string(due_date_input)
        if not new_due_date:
            print("Invalid date format. Keeping current due date.")
            new_due_date = None

    # Update recurring status
    print(f"Current recurring status: {'Yes (' + task.frequency + ')' if task.isRecurring else 'No'}")
    recurring_input = input("Update recurring status? (y/n, or press Enter to keep current): ").strip().lower()
    if recurring_input == "":
        new_is_recurring = None  # Keep current value
        new_frequency = None  # Keep current value
    elif recurring_input == 'y':
        is_recurring = input("Is this a recurring task? (y/n): ").strip().lower() == 'y'
        new_is_recurring = is_recurring

        if is_recurring:
            print("Select recurrence frequency:")
            print("1. Daily")
            print("2. Weekly")
            print("3. Monthly")
            frequency_choice = input("Enter choice (1-3): ").strip()

            frequency_map = {"1": "daily", "2": "weekly", "3": "monthly"}
            if frequency_choice in frequency_map:
                new_frequency = frequency_map[frequency_choice]
            else:
                print("Invalid choice. Keeping current frequency.")
                new_is_recurring = None  # Don't change recurring status
                new_frequency = None
        else:
            new_is_recurring = False
            new_frequency = None
    else:
        new_is_recurring = None  # Keep current value
        new_frequency = None  # Keep current value

    # Check if any changes were made
    if (new_title is None and new_description is None and
        new_priority is None and new_tags is None and
        new_due_date is None and new_is_recurring is None):
        print("No changes made.")
        return

    # Update the task
    success = repository.update_task(
        task_id,
        new_title,
        new_description,
        new_priority,
        new_tags
    )

    if success:
        print("Task updated successfully.")
    else:
        print("Error: Could not update task.")


def mark_task_complete(repository: TaskRepository):
    """Handle marking a task as complete."""
    print("\n--- Mark Task as Complete ---")
    
    try:
        task_id = int(input("Enter task ID to mark as complete: "))
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
        return
    
    if repository.mark_task_complete(task_id):
        print(f"Task {task_id} marked as complete.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def delete_task(repository: TaskRepository):
    """Handle deleting a task."""
    print("\n--- Delete Task ---")

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
        return

    if repository.delete_task(task_id):
        print(f"Task {task_id} deleted successfully.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def search_tasks(repository: TaskRepository):
    """Handle searching for tasks by keyword."""
    print("\n--- Search Tasks ---")
    keyword = input("Enter keyword to search (in title, description, or tags): ").strip().lower()

    if not keyword:
        print("Error: Keyword cannot be empty.")
        return

    tasks = repository.get_all_tasks()
    results = []

    for task in tasks:
        # Search in title, description, and tags
        if (keyword in task.title.lower() or
            keyword in task.description.lower() or
            any(keyword in tag for tag in task.tags)):
            results.append(task)

    if results:
        print(f"\nFound {len(results)} task(s) matching '{keyword}':")
        _display_tasks(results)
    else:
        print(f"No tasks found matching '{keyword}'.")


def filter_tasks(repository: TaskRepository):
    """Handle filtering tasks by status, priority, or tags."""
    print("\n--- Filter Tasks ---")
    print("Filter by:")
    print("1. Status (completed/incomplete)")
    print("2. Priority")
    print("3. Tags")
    print("4. Multiple criteria")

    try:
        filter_choice = int(input("Select filter type (1-4): "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    tasks = repository.get_all_tasks()
    filtered_tasks = tasks

    if filter_choice == 1:
        status_choice = input("Show completed tasks? (y/n): ").lower()
        completed = status_choice == 'y'
        filtered_tasks = [task for task in filtered_tasks if task.completed == completed]
    elif filter_choice == 2:
        print("Available priorities: 1. High, 2. Medium, 3. Low")
        try:
            priority_choice = int(input("Select priority (1-3): "))
            priority_map = {1: "High", 2: "Medium", 3: "Low"}
            if priority_choice in priority_map:
                priority_value = priority_map[priority_choice]
                filtered_tasks = [task for task in filtered_tasks if task.priority.value == priority_value]
            else:
                print("Invalid priority selection.")
                return
        except ValueError:
            print("Error: Please enter a valid number.")
            return
    elif filter_choice == 3:
        tag = input("Enter tag to filter by: ").strip().lower()
        if tag:
            filtered_tasks = [task for task in filtered_tasks if tag in task.tags]
    elif filter_choice == 4:
        # Multiple criteria filtering
        # Filter by status
        status_input = input("Filter by status? (y/n, or press Enter to skip): ").lower()
        if status_input == 'y':
            completed_input = input("Show completed tasks? (y/n): ").lower()
            completed = completed_input == 'y'
            filtered_tasks = [task for task in filtered_tasks if task.completed == completed]

        # Filter by priority
        priority_input = input("Filter by priority? (y/n, or press Enter to skip): ").lower()
        if priority_input == 'y':
            print("Available priorities: 1. High, 2. Medium, 3. Low")
            try:
                priority_choice = int(input("Select priority (1-3): "))
                priority_map = {1: "High", 2: "Medium", 3: "Low"}
                if priority_choice in priority_map:
                    priority_value = priority_map[priority_choice]
                    filtered_tasks = [task for task in filtered_tasks if task.priority.value == priority_value]
                else:
                    print("Invalid priority selection.")
                    return
            except ValueError:
                print("Error: Please enter a valid number.")
                return

        # Filter by tags
        tag_input = input("Filter by tag? (y/n, or press Enter to skip): ").lower()
        if tag_input == 'y':
            tag = input("Enter tag to filter by: ").strip().lower()
            if tag:
                filtered_tasks = [task for task in filtered_tasks if tag in task.tags]
    else:
        print("Invalid filter selection.")
        return

    if filtered_tasks:
        print(f"\nFiltered results ({len(filtered_tasks)} task(s)):")
        _display_tasks(filtered_tasks)
    else:
        print("No tasks match the filter criteria.")


def sort_tasks(repository: TaskRepository):
    """Handle sorting tasks by priority, title, or status."""
    print("\n--- Sort Tasks ---")
    print("Sort by:")
    print("1. Priority (High > Medium > Low)")
    print("2. Title (A-Z)")
    print("3. Status (Incomplete first)")

    try:
        sort_choice = int(input("Select sort option (1-3): "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    tasks = repository.get_all_tasks()

    if sort_choice == 1:
        # Sort by priority: High > Medium > Low
        priority_order = {"High": 3, "Medium": 2, "Low": 1}
        tasks.sort(key=lambda task: priority_order[task.priority.value], reverse=True)
    elif sort_choice == 2:
        # Sort by title alphabetically
        tasks.sort(key=lambda task: task.title.lower())
    elif sort_choice == 3:
        # Sort by status: Incomplete first
        tasks.sort(key=lambda task: task.completed)  # False (incomplete) comes before True (complete)
    else:
        print("Invalid sort selection.")
        return

    if tasks:
        print(f"\nSorted tasks ({len(tasks)} task(s)):")
        _display_tasks(tasks)
    else:
        print("No tasks to display.")


def _display_tasks(tasks):
    """Helper function to display a list of tasks in a formatted table."""
    if not tasks:
        print("No tasks to display.")
        return

    # Print table header
    print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<20} {'Title':<20} {'Description':<30}")
    print("-" * 95)

    # Print each task
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        priority = f"({task.priority.value})"
        tags_str = f"[{', '.join(task.tags)}]" if task.tags else "[]"
        title = task.title[:17] + "..." if len(task.title) > 20 else task.title
        description = task.description[:27] + "..." if len(task.description) > 30 else task.description
        print(f"{task.id:<4} {status:<8} {priority:<10} {tags_str:<20} {title:<20} {description:<30}")
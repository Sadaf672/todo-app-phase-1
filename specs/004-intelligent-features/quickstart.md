# Quickstart Guide: Intelligent Features - Recurring Tasks and Time-based Notifications

## Prerequisites

- Python 3.13+
- UV package manager
- The todo app installed and running

## Setup

1. Ensure you have the latest version of the todo app:
   ```bash
   uv sync
   ```

2. Install any additional dependencies (if needed):
   ```bash
   uv pip install -r requirements.txt
   ```

## Using Recurring Tasks

### Creating a Recurring Task

To create a task that repeats on a schedule:

```bash
# Create a daily recurring task
todo add "Take medication" --recurring daily

# Create a weekly recurring task with a due date
todo add "Team meeting" --due "2024-12-25T10:00:00" --recurring weekly

# Create a monthly recurring task
todo add "Pay rent" --recurring monthly --due "2024-12-01"
```

### Completing a Recurring Task

When you complete a recurring task, a new instance will automatically be created:

```bash
# Complete the task (this will create a new instance based on the recurrence pattern)
todo complete 123
```

## Using Due Dates and Notifications

### Setting Due Dates

Add due dates to your tasks:

```bash
# Add a task with a due date
todo add "Submit report" --due "2024-12-25T23:59:59"

# Add a task with both due date and priority
todo add "Prepare presentation" --due "2024-12-20T09:00:00" --priority High
```

### Notification System

The notification system runs in the background and checks for due tasks every 60 seconds. When a task is due, you'll see:

1. A visual indicator in the task list (overdue tasks will be highlighted)
2. A notification message in the console (if enabled)

## Viewing Tasks

### List All Tasks with Due Dates

```bash
# List all tasks (overdue tasks will be visually marked)
todo list

# Filter for tasks with due dates
todo list --has-due-date

# Filter for overdue tasks only
todo list --overdue
```

### Search and Filter

You can still use all existing search and filter functionality:

```bash
# Search for tasks containing a keyword
todo search "meeting"

# Filter by priority
todo list --priority High

# Filter by completion status
todo list --status pending
```

## Configuration

### Notification Settings

The notification system is enabled by default. To disable it:

```bash
# This would be implemented as a configuration option
# For now, notifications are part of the background service
```

## Development

### Running the Notification Service

The notification service runs automatically when the todo app is running. To run it separately during development:

```bash
# The service is integrated into the main application
# No separate command needed
```

### Testing the Features

Run the tests to ensure everything works correctly:

```bash
# Run all tests
uv run pytest

# Run tests for the new features specifically
uv run pytest tests/test_services/test_recurring_service.py
uv run pytest tests/test_services/test_notification_service.py
```
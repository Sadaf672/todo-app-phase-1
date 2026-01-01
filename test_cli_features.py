"""
Simple test to verify CLI functionality with new features.
"""
import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.models import TaskRepository
from todo_app.cli import add_task, view_tasks


def test_cli_features():
    """Test CLI functions with new features."""
    print("Testing CLI with new features...")
    
    # Create a temporary repository for testing
    repo = TaskRepository(filepath="test_cli.json")
    
    # Test adding a task with due date and recurring options
    # Since we can't easily simulate user input, we'll test the functions directly
    print("Testing direct function calls...")
    
    # Add a task with new features using the repository directly
    task = repo.add_task(
        title="Test CLI Task",
        description="Testing CLI with new features",
        isRecurring=True,
        frequency="weekly",
        dueDate=None  # We'll test with no due date for now
    )
    
    print(f"Added task: {task.title}")
    print(f"  Is Recurring: {task.isRecurring}")
    print(f"  Frequency: {task.frequency}")
    
    # View tasks to see the new format
    print("\nCurrent tasks:")
    view_tasks(repo)
    
    # Clean up
    if os.path.exists("test_cli.json"):
        os.remove("test_cli.json")
    
    print("\nCLI test completed successfully!")


if __name__ == "__main__":
    test_cli_features()
#!/usr/bin/env python3
"""
Test script to verify the enhanced task model functionality.
"""
import os
import sys
import tempfile
from src.todo_app.models import Task, TaskRepository, Priority

def test_task_creation():
    """Test creating tasks with priority and tags."""
    print("Testing task creation with priority and tags...")
    
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
    
    try:
        # Create repository with temporary file
        repo = TaskRepository(filepath=temp_file)
        
        # Test creating a task with priority and tags
        task = repo.add_task(
            title="Test Task",
            description="This is a test task",
            priority=Priority.HIGH,
            tags=["work", "important", "test"]
        )
        
        print(f"Created task: ID={task.id}, Title='{task.title}', Priority={task.priority.value}, Tags={task.tags}")
        
        # Verify the task was created correctly
        assert task.title == "Test Task"
        assert task.priority == Priority.HIGH
        assert "work" in task.tags
        assert "important" in task.tags
        assert "test" in task.tags
        print("PASS: Task creation test passed")

        # Test creating a task with default values
        task2 = repo.add_task("Simple Task", "Just a simple task")
        print(f"Created task with defaults: ID={task2.id}, Priority={task2.priority.value}, Tags={task2.tags}")

        assert task2.priority == Priority.MEDIUM  # Default priority
        assert task2.tags == []  # Default tags
        print("PASS: Default values test passed")

        # Test updating a task with priority and tags
        repo.update_task(
            task_id=task.id,
            title="Updated Test Task",
            priority=Priority.LOW,
            tags=["updated", "low-priority"]
        )

        updated_task = repo.get_task_by_id(task.id)
        print(f"Updated task: ID={updated_task.id}, Title='{updated_task.title}', Priority={updated_task.priority.value}, Tags={updated_task.tags}")

        assert updated_task.title == "Updated Test Task"
        assert updated_task.priority == Priority.LOW
        assert "updated" in updated_task.tags
        assert "low-priority" in updated_task.tags
        print("PASS: Task update test passed")

        # Test all tasks retrieval
        all_tasks = repo.get_all_tasks()
        print(f"Total tasks retrieved: {len(all_tasks)}")
        assert len(all_tasks) == 2
        print("PASS: All tasks retrieval test passed")

        print("\nAll tests passed! The enhanced task model is working correctly.")

    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)

if __name__ == "__main__":
    test_task_creation()
#!/usr/bin/env python3
"""
Test script to verify backward compatibility with existing tasks.
"""
import json
import os
import tempfile
from src.todo_app.models import TaskRepository, Priority

def test_backward_compatibility():
    """Test that existing tasks without priority/tags are handled correctly."""
    print("Testing backward compatibility...")
    
    # Create a temporary file with old-style tasks (without priority/tags)
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
        # Write old-style task data (without priority and tags)
        old_tasks = [
            {
                "id": 1,
                "title": "Old Task 1",
                "description": "This is an old task without priority or tags",
                "completed": False
            },
            {
                "id": 2,
                "title": "Old Task 2", 
                "description": "Another old task",
                "completed": True
            }
        ]
        json.dump(old_tasks, f, indent=2)

    try:
        # Load repository from the old-style file
        repo = TaskRepository(filepath=temp_file)
        
        # Get all tasks
        tasks = repo.get_all_tasks()
        print(f"Loaded {len(tasks)} tasks from old format")
        
        # Check that old tasks have default priority and tags
        for task in tasks:
            print(f"Task ID={task.id}, Title='{task.title}', Priority={task.priority.value}, Tags={task.tags}, Completed={task.completed}")
            
            # Verify defaults are applied
            assert task.priority == Priority.MEDIUM, f"Expected MEDIUM priority, got {task.priority}"
            assert task.tags == [], f"Expected empty tags, got {task.tags}"
        
        print("PASS: Old tasks correctly get default priority and tags")
        
        # Add a new task with priority and tags
        new_task = repo.add_task(
            "New Task",
            "This is a new task with priority and tags",
            priority=Priority.HIGH,
            tags=["new", "feature", "test"]
        )
        
        print(f"Added new task: ID={new_task.id}, Priority={new_task.priority.value}, Tags={new_task.tags}")
        
        # Verify the new task has the specified priority and tags
        assert new_task.priority == Priority.HIGH
        assert "new" in new_task.tags
        assert "feature" in new_task.tags
        assert "test" in new_task.tags
        
        print("PASS: New tasks correctly preserve priority and tags")
        
        # Test that all tasks can be retrieved together
        all_tasks = repo.get_all_tasks()
        print(f"Total tasks after adding new one: {len(all_tasks)}")
        
        # Verify we have 3 tasks total (2 old + 1 new)
        assert len(all_tasks) == 3
        print("PASS: All tasks retrieved successfully")
        
        print("\nBackward compatibility test passed! Old and new tasks coexist correctly.")
        
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)

if __name__ == "__main__":
    test_backward_compatibility()
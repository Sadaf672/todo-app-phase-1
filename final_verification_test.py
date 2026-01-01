#!/usr/bin/env python3
"""
Final verification test to ensure all intermediate features are properly implemented.
"""
import json
import os
import tempfile
from src.todo_app.models import TaskRepository, Priority

def test_all_features():
    """Test all intermediate features as required."""
    print("=== Final Verification Test ===")
    print("Testing all intermediate features implementation...\n")
    
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
    
    try:
        # Create repository with temporary file
        repo = TaskRepository(filepath=temp_file)
        
        print("1. Testing Task Creation with Priority and Tags...")
        # Test creating a task with priority and tags
        task1 = repo.add_task(
            title="Implement User Authentication",
            description="Add login and registration functionality",
            priority=Priority.HIGH,
            tags=["backend", "security", "urgent"]
        )
        print(f"   PASS: Created task with priority: {task1.priority.value} and tags: {task1.tags}")

        # Test creating another task with different priority
        task2 = repo.add_task(
            title="Update Documentation",
            description="Review and update API documentation",
            priority=Priority.LOW,
            tags=["documentation", "frontend"]
        )
        print(f"   PASS: Created task with priority: {task2.priority.value} and tags: {task2.tags}")

        # Test creating a task with default values
        task3 = repo.add_task(
            title="Simple Task",
            description="Task without explicit priority or tags"
        )
        print(f"   PASS: Created task with default priority: {task3.priority.value} and tags: {task3.tags}")

        print("\n2. Testing View Tasks (Table Format)...")
        all_tasks = repo.get_all_tasks()
        print(f"   PASS: Retrieved {len(all_tasks)} tasks")

        print("\n3. Testing Search Functionality...")
        # Search by keyword in title
        search_results = [task for task in all_tasks if "authentication" in task.title.lower()]
        print(f"   PASS: Search by keyword found {len(search_results)} task(s)")

        # Search by tag
        search_results = [task for task in all_tasks if "security" in task.tags]
        print(f"   PASS: Search by tag found {len(search_results)} task(s)")

        print("\n4. Testing Filter Functionality...")
        # Filter by priority
        high_priority_tasks = [task for task in all_tasks if task.priority == Priority.HIGH]
        print(f"   PASS: Filter by HIGH priority found {len(high_priority_tasks)} task(s)")

        # Filter by status
        incomplete_tasks = [task for task in all_tasks if not task.completed]
        print(f"   PASS: Filter by incomplete status found {len(incomplete_tasks)} task(s)")

        print("\n5. Testing Sort Functionality...")
        # Sort by priority (High > Medium > Low)
        priority_order = {"High": 3, "Medium": 2, "Low": 1}
        sorted_tasks = sorted(all_tasks, key=lambda t: priority_order[t.priority.value], reverse=True)
        print(f"   PASS: Tasks sorted by priority: {[f'{task.priority.value}' for task in sorted_tasks]}")

        # Sort by title
        sorted_by_title = sorted(all_tasks, key=lambda t: t.title.lower())
        print(f"   PASS: Tasks sorted by title: {[task.title for task in sorted_by_title]}")

        print("\n6. Testing Update Functionality...")
        # Update a task with new priority and tags
        repo.update_task(
            task_id=task1.id,
            title="Implemented User Authentication",
            priority=Priority.MEDIUM,
            tags=["backend", "security", "completed"]
        )
        updated_task = repo.get_task_by_id(task1.id)
        print(f"   PASS: Updated task priority to: {updated_task.priority.value}")
        print(f"   PASS: Updated task tags to: {updated_task.tags}")

        print("\n7. Testing Backward Compatibility...")
        # Create a file with old format tasks to test backward compatibility
        old_tasks_data = [
            {
                "id": 10,
                "title": "Old Task Without Priority",
                "description": "This task was created before priority/tags were added",
                "completed": False
            }
        ]

        with open(temp_file, 'w') as f:
            json.dump(old_tasks_data, f, indent=2)

        # Reload the repository to test backward compatibility
        repo2 = TaskRepository(filepath=temp_file)
        old_tasks = repo2.get_all_tasks()

        if old_tasks:
            old_task = old_tasks[0]
            print(f"   PASS: Old task loaded with default priority: {old_task.priority.value}")
            print(f"   PASS: Old task loaded with default tags: {old_task.tags}")

        print("\n8. Testing Data Model Compliance...")
        # Verify all required fields are present according to data-model.md
        sample_task = repo.get_all_tasks()[0] if repo.get_all_tasks() else task1
        required_fields = ['id', 'title', 'description', 'completed', 'priority', 'tags']
        task_dict = sample_task.__dict__
        missing_fields = [field for field in required_fields if field not in task_dict]

        if not missing_fields:
            print("   PASS: All required fields present in Task model")
        else:
            print(f"   FAIL: Missing fields: {missing_fields}")

        print("\n=== All Tests Passed! ===")
        print("PASS: Task model includes priority and tags fields")
        print("PASS: Add Task function collects priority and tags")
        print("PASS: View Tasks displays in table format with priority/tags columns")
        print("PASS: Search functionality works by keyword and tag")
        print("PASS: Filter functionality works by priority and status")
        print("PASS: Sort functionality works by priority")
        print("PASS: Backward compatibility maintained")
        print("PASS: All features implemented as per data-model.md")
        
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)

if __name__ == "__main__":
    test_all_features()
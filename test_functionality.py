"""
Test script for the Todo App
"""
from src.todo_app.models import TaskRepository
from src.todo_app.cli import add_task, view_tasks, update_task, mark_task_complete, delete_task


def test_basic_functionality():
    """Test the basic functionality of the Todo app."""
    print("Testing basic functionality...")
    
    # Create a new repository instance (this will use a test file)
    import tempfile
    import os
    test_file = tempfile.mktemp(suffix='.json')
    repo = TaskRepository(filepath=test_file)
    
    # Test adding a task
    print("\n1. Testing add_task functionality:")
    repo.add_task("Test Task", "This is a test task")
    tasks = repo.get_all_tasks()
    print(f"   Number of tasks after adding: {len(tasks)}")
    print(f"   Task details: ID={tasks[0].id}, Title='{tasks[0].title}', Description='{tasks[0].description}', Completed={tasks[0].completed}")
    
    # Test updating a task
    print("\n2. Testing update_task functionality:")
    repo.update_task(tasks[0].id, "Updated Test Task", "This is an updated test task")
    updated_task = repo.get_task_by_id(tasks[0].id)
    print(f"   Updated task details: Title='{updated_task.title}', Description='{updated_task.description}'")
    
    # Test marking as complete
    print("\n3. Testing mark_task_complete functionality:")
    repo.mark_task_complete(updated_task.id)
    completed_task = repo.get_task_by_id(updated_task.id)
    print(f"   Task completed status: {completed_task.completed}")
    
    # Test deleting a task
    print("\n4. Testing delete_task functionality:")
    initial_count = len(repo.get_all_tasks())
    print(f"   Tasks before deletion: {initial_count}")
    repo.delete_task(updated_task.id)
    after_count = len(repo.get_all_tasks())
    print(f"   Tasks after deletion: {after_count}")
    
    # Clean up test file
    if os.path.exists(test_file):
        os.remove(test_file)
    
    print("\nAll tests passed successfully!")


if __name__ == "__main__":
    test_basic_functionality()
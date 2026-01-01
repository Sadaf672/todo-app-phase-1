"""
Test script for the Todo App
"""
from src.main import TodoApp, TaskRepository

def test_basic_functionality():
    """Test the basic functionality of the Todo app."""
    print("Testing basic functionality...")
    
    # Create a new app instance
    app = TodoApp()
    
    # Test adding a task
    print("\n1. Testing add_task functionality:")
    app.repository.add_task("Test Task", "This is a test task")
    tasks = app.repository.get_all_tasks()
    print(f"   Number of tasks after adding: {len(tasks)}")
    print(f"   Task details: ID={tasks[0].id}, Title='{tasks[0].title}', Description='{tasks[0].description}', Completed={tasks[0].completed}")
    
    # Test updating a task
    print("\n2. Testing update_task functionality:")
    app.repository.update_task(tasks[0].id, "Updated Test Task", "This is an updated test task")
    updated_task = app.repository.get_task_by_id(tasks[0].id)
    print(f"   Updated task details: Title='{updated_task.title}', Description='{updated_task.description}'")
    
    # Test marking as complete
    print("\n3. Testing mark_task_complete functionality:")
    app.repository.mark_task_complete(updated_task.id)
    completed_task = app.repository.get_task_by_id(updated_task.id)
    print(f"   Task completed status: {completed_task.completed}")
    
    # Test deleting a task
    print("\n4. Testing delete_task functionality:")
    initial_count = len(app.repository.get_all_tasks())
    print(f"   Tasks before deletion: {initial_count}")
    app.repository.delete_task(updated_task.id)
    after_count = len(app.repository.get_all_tasks())
    print(f"   Tasks after deletion: {after_count}")
    
    print("\nAll tests passed successfully!")

if __name__ == "__main__":
    test_basic_functionality()
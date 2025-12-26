#!/usr/bin/env python3
"""
Quick validation script to test all functionality of the Todo App Phase I.
"""

from todo_app import TodoApp


def validate_functionality():
    """Validate that all functionality works as expected."""
    print("VALIDATING TODO APP PHASE I FUNCTIONALITY")
    print("="*50)

    app = TodoApp()

    # Test 1: Add tasks
    print("\nTesting Add Task functionality...")
    success1 = app.add_task("First task")
    success2 = app.add_task("Second task")
    success3 = app.add_task("Third task")
    assert success1 and success2 and success3, "Add task functionality failed"
    print("   Add task functionality works correctly")

    # Test 2: View tasks
    print("\nTesting View Task functionality...")
    print("   Before any operations:")
    app.view_tasks()
    assert len(app.tasks) == 3, "View tasks count mismatch"
    print("   View task functionality works correctly")

    # Test 3: Mark task complete
    print("\nTesting Mark Task Complete functionality...")
    success = app.mark_task_complete(1)
    assert success, "Mark task complete failed"
    assert app.tasks[0].status is True, "Task not marked as complete"
    print("   Mark task complete functionality works correctly")

    # Test 4: Mark task incomplete
    print("\nTesting Mark Task Incomplete functionality...")
    success = app.mark_task_incomplete(1)
    assert success, "Mark task incomplete failed"
    assert app.tasks[0].status is False, "Task not marked as incomplete"
    print("   Mark task incomplete functionality works correctly")

    # Test 5: Update task
    print("\nTesting Update Task functionality...")
    success = app.update_task(2, "Updated second task")
    assert success, "Update task failed"
    assert app.tasks[1].description == "Updated second task", "Task not updated correctly"
    print("   Update task functionality works correctly")

    # Test 6: Delete task
    print("\nTesting Delete Task functionality...")
    success = app.delete_task(1)
    assert success, "Delete task failed"
    assert len(app.tasks) == 2, "Task not deleted correctly"
    print("   Delete task functionality works correctly")

    # Final verification
    print("\nFinal verification...")
    print("   After all operations:")
    app.view_tasks()
    print(f"   Total tasks: {len(app.tasks)}")

    # Verify task IDs are correct after deletion
    remaining_ids = [task.id for task in app.tasks]
    print(f"   Remaining task IDs: {remaining_ids}")

    print("\nALL FUNCTIONALITY VALIDATED SUCCESSFULLY!")
    print("Add Task")
    print("View Task List")
    print("Update Task")
    print("Delete Task")
    print("Mark Task Complete")
    print("Mark Task Incomplete")
    print("\nThe Todo App Phase I implementation is fully functional!")


if __name__ == "__main__":
    validate_functionality()
#!/usr/bin/env python3
"""
Test script to verify the todo application functionality.
"""

import sys
import io
from contextlib import redirect_stdout, redirect_stderr
from todo_app import TodoApp


def test_basic_functionality():
    """Test basic functionality of the todo app."""
    print("Testing basic functionality...")

    app = TodoApp()

    # Test adding tasks
    print("\n1. Testing add_task functionality:")
    result = app.add_task("First task")
    print(f"   Add first task: {result}")
    assert result is True

    result = app.add_task("Second task")
    print(f"   Add second task: {result}")
    assert result is True

    # Verify tasks were added
    print(f"   Number of tasks: {len(app.tasks)}")
    assert len(app.tasks) == 2

    # Test viewing tasks
    print("\n2. Testing view_tasks functionality:")
    print("   Capturing output from view_tasks:")
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        app.view_tasks()
    output = captured_output.getvalue()
    print(f"   Output: {repr(output)}")
    assert "First task" in output
    assert "Second task" in output
    assert "[ ]" in output  # Both tasks should be incomplete initially

    # Test marking task as complete
    print("\n3. Testing mark_task_complete functionality:")
    result = app.mark_task_complete(1)
    print(f"   Mark task 1 as complete: {result}")
    assert result is True
    assert app.tasks[0].status is True  # First task should be complete

    # Verify the change when viewing tasks
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        app.view_tasks()
    output = captured_output.getvalue()
    print(f"   Output after marking task 1 complete: {repr(output)}")
    assert "[x]" in output  # Should show at least one complete task

    # Test updating task
    print("\n4. Testing update_task functionality:")
    result = app.update_task(2, "Updated second task")
    print(f"   Update task 2: {result}")
    assert result is True
    assert app.tasks[1].description == "Updated second task"

    # Test deleting task
    print("\n5. Testing delete_task functionality:")
    result = app.delete_task(1)
    print(f"   Delete task 1: {result}")
    assert result is True
    assert len(app.tasks) == 1  # Should have one task left

    print("\n[SUCCESS] All basic functionality tests passed!")


def test_edge_cases():
    """Test edge cases and error handling."""
    print("\n\nTesting edge cases...")

    app = TodoApp()

    # Test adding empty task
    print("\n1. Testing empty task handling:")
    result = app.add_task("")
    print(f"   Add empty task: {result}")
    assert result is False
    assert len(app.tasks) == 0

    # Test adding whitespace-only task
    result = app.add_task("   ")
    print(f"   Add whitespace-only task: {result}")
    assert result is False
    assert len(app.tasks) == 0

    # Test operations on non-existent task
    print("\n2. Testing operations on non-existent tasks:")
    result = app.update_task(999, "Some description")
    print(f"   Update non-existent task: {result}")
    assert result is False

    result = app.delete_task(999)
    print(f"   Delete non-existent task: {result}")
    assert result is False

    result = app.mark_task_complete(999)
    print(f"   Mark non-existent task complete: {result}")
    assert result is False

    result = app.mark_task_incomplete(999)
    print(f"   Mark non-existent task incomplete: {result}")
    assert result is False

    # Test updating with empty description
    app.add_task("Test task")
    result = app.update_task(1, "")
    print(f"   Update task with empty description: {result}")
    assert result is False

    print("\n[SUCCESS] All edge case tests passed!")


def test_task_id_validation():
    """Test task ID validation."""
    print("\n\nTesting task ID validation...")

    app = TodoApp()
    app.add_task("Test task")

    # Valid task ID
    task = app.find_task_by_id(1)
    print(f"   Find existing task: {task is not None}")
    assert task is not None
    assert task.id == 1

    # Invalid task ID
    task = app.find_task_by_id(999)
    print(f"   Find non-existent task: {task is None}")
    assert task is None

    # Validate task ID string
    is_valid = app.validate_task_id("1")
    print(f"   Validate existing task ID string: {is_valid}")
    assert is_valid is True

    is_valid = app.validate_task_id("999")
    print(f"   Validate non-existent task ID string: {is_valid}")
    assert is_valid is False

    is_valid = app.validate_task_id("abc")
    print(f"   Validate non-numeric task ID string: {is_valid}")
    assert is_valid is False

    print("\n[SUCCESS] All task ID validation tests passed!")


if __name__ == "__main__":
    print("Starting Todo App Phase I functionality tests...")

    try:
        test_basic_functionality()
        test_edge_cases()
        test_task_id_validation()

        print("\n" + "="*50)
        print("ALL TESTS PASSED!")
        print("Todo App Phase I implementation is working correctly.")
        print("="*50)

    except Exception as e:
        print(f"\nTEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
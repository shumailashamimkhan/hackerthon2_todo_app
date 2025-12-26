import pytest
from todo_app import TodoApp, Task


class TestTodoApp:
    """Unit tests for the TodoApp class."""

    def setup_method(self):
        """Set up a fresh TodoApp instance for each test."""
        self.app = TodoApp()

    def test_add_task_success(self):
        """Test adding a valid task."""
        result = self.app.add_task("Test task description")
        assert result is True
        assert len(self.app.tasks) == 1
        assert self.app.tasks[0].id == 1
        assert self.app.tasks[0].description == "Test task description"
        assert self.app.tasks[0].status is False

    def test_add_task_empty_description(self):
        """Test adding a task with empty description."""
        result = self.app.add_task("")
        assert result is False
        assert len(self.app.tasks) == 0

    def test_add_task_whitespace_description(self):
        """Test adding a task with whitespace-only description."""
        result = self.app.add_task("   ")
        assert result is False
        assert len(self.app.tasks) == 0

    def test_add_multiple_tasks(self):
        """Test adding multiple tasks with sequential IDs."""
        self.app.add_task("First task")
        self.app.add_task("Second task")
        assert len(self.app.tasks) == 2
        assert self.app.tasks[0].id == 1
        assert self.app.tasks[1].id == 2

    def test_view_tasks_empty_list(self, capsys):
        """Test viewing tasks when the list is empty."""
        self.app.view_tasks()
        captured = capsys.readouterr()
        assert "No tasks in the list" in captured.out

    def test_view_tasks_with_tasks(self, capsys):
        """Test viewing tasks when the list has tasks."""
        self.app.add_task("First task")
        self.app.add_task("Second task")
        self.app.tasks[0].status = True  # Mark first task as complete
        self.app.view_tasks()
        captured = capsys.readouterr()
        assert "1. [x] First task" in captured.out
        assert "2. [ ] Second task" in captured.out

    def test_update_task_success(self):
        """Test updating a task description."""
        self.app.add_task("Original description")
        result = self.app.update_task(1, "Updated description")
        assert result is True
        assert self.app.tasks[0].description == "Updated description"

    def test_update_task_invalid_id(self):
        """Test updating a task with invalid ID."""
        self.app.add_task("Original description")
        result = self.app.update_task(999, "Updated description")
        assert result is False

    def test_update_task_empty_description(self):
        """Test updating a task with empty description."""
        self.app.add_task("Original description")
        result = self.app.update_task(1, "")
        assert result is False
        assert self.app.tasks[0].description == "Original description"

    def test_update_task_whitespace_description(self):
        """Test updating a task with whitespace-only description."""
        self.app.add_task("Original description")
        result = self.app.update_task(1, "   ")
        assert result is False
        assert self.app.tasks[0].description == "Original description"

    def test_delete_task_success(self):
        """Test deleting a task."""
        self.app.add_task("First task")
        self.app.add_task("Second task")
        result = self.app.delete_task(1)
        assert result is True
        assert len(self.app.tasks) == 1
        assert self.app.tasks[0].id == 2

    def test_delete_task_invalid_id(self):
        """Test deleting a task with invalid ID."""
        self.app.add_task("First task")
        result = self.app.delete_task(999)
        assert result is False
        assert len(self.app.tasks) == 1

    def test_mark_task_complete_success(self):
        """Test marking a task as complete."""
        self.app.add_task("Test task")
        result = self.app.mark_task_complete(1)
        assert result is True
        assert self.app.tasks[0].status is True

    def test_mark_task_complete_already_complete(self):
        """Test marking a task that's already complete."""
        self.app.add_task("Test task")
        self.app.mark_task_complete(1)
        result = self.app.mark_task_complete(1)
        assert result is False

    def test_mark_task_complete_invalid_id(self):
        """Test marking a task with invalid ID."""
        self.app.add_task("Test task")
        result = self.app.mark_task_complete(999)
        assert result is False

    def test_mark_task_incomplete_success(self):
        """Test marking a task as incomplete."""
        self.app.add_task("Test task")
        self.app.mark_task_complete(1)  # First mark as complete
        result = self.app.mark_task_incomplete(1)
        assert result is True
        assert self.app.tasks[0].status is False

    def test_mark_task_incomplete_already_incomplete(self):
        """Test marking a task that's already incomplete."""
        self.app.add_task("Test task")
        result = self.app.mark_task_incomplete(1)
        assert result is False

    def test_mark_task_incomplete_invalid_id(self):
        """Test marking a task with invalid ID."""
        self.app.add_task("Test task")
        result = self.app.mark_task_incomplete(999)
        assert result is False

    def test_find_task_by_id_success(self):
        """Test finding a task by its ID."""
        self.app.add_task("Test task")
        task = self.app.find_task_by_id(1)
        assert task is not None
        assert task.id == 1
        assert task.description == "Test task"

    def test_find_task_by_id_not_found(self):
        """Test finding a task with non-existent ID."""
        self.app.add_task("Test task")
        task = self.app.find_task_by_id(999)
        assert task is None

    def test_validate_task_id_valid(self):
        """Test validating a valid task ID."""
        self.app.add_task("Test task")
        is_valid = self.app.validate_task_id("1")
        assert is_valid is True

    def test_validate_task_id_invalid_string(self):
        """Test validating an invalid task ID string."""
        self.app.add_task("Test task")
        is_valid = self.app.validate_task_id("abc")
        assert is_valid is False

    def test_validate_task_id_not_exists(self):
        """Test validating a task ID that doesn't exist."""
        self.app.add_task("Test task")
        is_valid = self.app.validate_task_id("999")
        assert is_valid is False
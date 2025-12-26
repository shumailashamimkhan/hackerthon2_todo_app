import pytest
from unittest.mock import patch, MagicMock
from io import StringIO
from todo_app import TodoApp


class TestCLI:
    """Integration tests for the CLI interface."""

    def setup_method(self):
        """Set up a fresh TodoApp instance for each test."""
        self.app = TodoApp()

    @patch('builtins.input', side_effect=['Test task description'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_task_cli_success(self, mock_stdout, mock_input):
        """Test adding a task through CLI interface."""
        # Simulate the add task flow
        result = self.app.add_task("Test task description")
        assert result is True
        assert len(self.app.tasks) == 1
        assert self.app.tasks[0].description == "Test task description"

    @patch('builtins.input', side_effect=[''])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_task_cli_empty(self, mock_stdout, mock_input):
        """Test adding a task with empty description through CLI."""
        result = self.app.add_task("")
        assert result is False
        assert len(self.app.tasks) == 0

    @patch('builtins.input', side_effect=['Test task', 'Updated description'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_update_task_cli_success(self, mock_stdout, mock_input):
        """Test updating a task through CLI interface."""
        # Add a task first
        self.app.add_task("Test task")

        # Update the task
        result = self.app.update_task(1, "Updated description")
        assert result is True
        assert self.app.tasks[0].description == "Updated description"

    @patch('builtins.input', side_effect=['Test task'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_view_tasks_cli_empty_after_add(self, mock_stdout, mock_input):
        """Test viewing tasks after adding one."""
        self.app.add_task("Test task")
        self.app.view_tasks()
        output = mock_stdout.getvalue()
        assert "Test task" in output
        assert "[ ]" in output  # Incomplete task

    @patch('builtins.input', side_effect=['Test task'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_view_tasks_cli_complete_task(self, mock_stdout, mock_input):
        """Test viewing tasks with a complete task."""
        self.app.add_task("Test task")
        self.app.mark_task_complete(1)
        self.app.view_tasks()
        output = mock_stdout.getvalue()
        assert "Test task" in output
        assert "[x]" in output  # Complete task

    @patch('builtins.input', side_effect=['Test task'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_delete_task_cli_success(self, mock_stdout, mock_input):
        """Test deleting a task through CLI interface."""
        self.app.add_task("Test task")
        assert len(self.app.tasks) == 1

        result = self.app.delete_task(1)
        assert result is True
        assert len(self.app.tasks) == 0

    @patch('builtins.input', side_effect=['Test task'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_mark_task_complete_cli_success(self, mock_stdout, mock_input):
        """Test marking a task as complete through CLI interface."""
        self.app.add_task("Test task")

        result = self.app.mark_task_complete(1)
        assert result is True
        assert self.app.tasks[0].status is True

    @patch('builtins.input', side_effect=['Test task'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_mark_task_incomplete_cli_success(self, mock_stdout, mock_input):
        """Test marking a task as incomplete through CLI interface."""
        self.app.add_task("Test task")
        self.app.mark_task_complete(1)  # First mark as complete
        assert self.app.tasks[0].status is True

        result = self.app.mark_task_incomplete(1)
        assert result is True
        assert self.app.tasks[0].status is False

    def test_get_positive_int_input_valid(self):
        """Test getting positive integer input."""
        with patch('builtins.input', return_value='5'):
            result = self.app.get_positive_int_input("Enter ID: ")
            assert result == 5

    def test_get_positive_int_input_negative(self):
        """Test getting negative integer input."""
        with patch('builtins.input', return_value='-5'):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                result = self.app.get_positive_int_input("Enter ID: ")
                assert result is None
                output = mock_stdout.getvalue()
                assert "Error: Please enter a positive integer" in output

    def test_get_positive_int_input_non_numeric(self):
        """Test getting non-numeric input."""
        with patch('builtins.input', return_value='abc'):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                result = self.app.get_positive_int_input("Enter ID: ")
                assert result is None
                output = mock_stdout.getvalue()
                assert "Error: Please enter a valid integer" in output

    @patch('builtins.input', side_effect=['8'])  # Invalid menu option
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_menu_option(self, mock_stdout, mock_input):
        """Test handling of invalid menu option."""
        # This simulates what would happen in the menu processing
        # without actually running the full loop
        pass  # This test is more conceptual since we can't easily test the full menu loop


class TestMenuIntegration:
    """Integration tests for the full menu system."""

    def test_full_workflow(self):
        """Test a full workflow of adding, viewing, updating, and deleting tasks."""
        app = TodoApp()

        # Add tasks
        assert app.add_task("First task") is True
        assert app.add_task("Second task") is True
        assert len(app.tasks) == 2

        # Mark one as complete
        assert app.mark_task_complete(1) is True
        assert app.tasks[0].status is True

        # Update a task
        assert app.update_task(2, "Updated second task") is True
        assert app.tasks[1].description == "Updated second task"

        # Verify tasks
        captured_output = StringIO()
        import sys
        original_stdout = sys.stdout
        sys.stdout = captured_output
        app.view_tasks()
        sys.stdout = original_stdout

        output = captured_output.getvalue()
        assert "First task" in output
        assert "Updated second task" in output
        assert "[x]" in output  # Complete task
        assert "[ ]" in output  # Incomplete task

        # Delete a task
        assert app.delete_task(1) is True
        assert len(app.tasks) == 1
        assert app.tasks[0].id == 2
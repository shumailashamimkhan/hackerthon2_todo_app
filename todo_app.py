#!/usr/bin/env python3
"""
Todo Application - Phase I

A console-based todo application with in-memory storage.
Features:
- Add tasks
- View task list
- Update task descriptions
- Delete tasks
- Mark tasks complete/incomplete
"""

from dataclasses import dataclass
from typing import List, Optional
import sys


@dataclass
class Task:
    """Represents a single todo task."""
    id: int
    description: str
    status: bool = False  # False = incomplete, True = complete


class TodoApp:
    """Main Todo Application class."""

    def __init__(self):
        """Initialize the todo application."""
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, description: str) -> bool:
        """
        Add a new task to the list.

        Args:
            description: The task description

        Returns:
            bool: True if task was added successfully, False otherwise
        """
        if not description or description.strip() == "":
            print("Error: Task description cannot be empty")
            return False

        task = Task(id=self.next_id, description=description.strip())
        self.tasks.append(task)
        print(f"Task added successfully with ID {self.next_id}")
        self.next_id += 1
        return True

    def view_tasks(self) -> None:
        """Display all tasks with their status."""
        if not self.tasks:
            print("No tasks in the list")
            return

        for task in self.tasks:
            status = "[x]" if task.status else "[ ]"
            print(f"{task.id}. {status} {task.description}")

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update a task's description.

        Args:
            task_id: ID of the task to update
            new_description: New description for the task

        Returns:
            bool: True if task was updated successfully, False otherwise
        """
        if not new_description or new_description.strip() == "":
            print("Error: Task description cannot be empty")
            return False

        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found")
            return False

        task.description = new_description.strip()
        print(f"Task {task_id} updated successfully")
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            bool: True if task was deleted successfully, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found")
            return False

        self.tasks.remove(task)
        print(f"Task {task_id} deleted successfully")
        return True

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            bool: True if task was marked complete successfully, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found")
            return False

        if task.status:
            print(f"Task {task_id} is already marked as complete")
            return False

        task.status = True
        print(f"Task {task_id} marked as complete")
        return True

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark incomplete

        Returns:
            bool: True if task was marked incomplete successfully, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found")
            return False

        if not task.status:
            print(f"Task {task_id} is already marked as incomplete")
            return False

        task.status = False
        print(f"Task {task_id} marked as incomplete")
        return True

    def find_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: ID to search for

        Returns:
            Task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def validate_task_id(self, task_id: str) -> bool:
        """
        Validate if the task ID is a valid integer and exists in the list.

        Args:
            task_id: String representation of task ID

        Returns:
            bool: True if valid, False otherwise
        """
        try:
            id_num = int(task_id)
            return self.find_task_by_id(id_num) is not None
        except ValueError:
            return False

    def get_positive_int_input(self, prompt: str) -> Optional[int]:
        """
        Get a positive integer input from the user.

        Args:
            prompt: The prompt to display to the user

        Returns:
            int if valid input, None otherwise
        """
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Error: Please enter a positive integer")
                return None
        except ValueError:
            print("Error: Please enter a valid integer")
            return None

    def run(self):
        """Main application loop."""
        print("Welcome to the Todo App!")

        while True:
            print("\n1. Add Task")
            print("2. View Task List")
            print("3. Update Task")
            print("4. Delete Task")
            print("5. Mark Task Complete")
            print("6. Mark Task Incomplete")
            print("7. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                description = input("Enter task description: ")
                self.add_task(description)

            elif choice == "2":
                self.view_tasks()

            elif choice == "3":
                task_id = self.get_positive_int_input("Enter task ID to update: ")
                if task_id is not None:
                    new_description = input("Enter new description: ")
                    self.update_task(task_id, new_description)

            elif choice == "4":
                task_id = self.get_positive_int_input("Enter task ID to delete: ")
                if task_id is not None:
                    self.delete_task(task_id)

            elif choice == "5":
                task_id = self.get_positive_int_input("Enter task ID to mark complete: ")
                if task_id is not None:
                    self.mark_task_complete(task_id)

            elif choice == "6":
                task_id = self.get_positive_int_input("Enter task ID to mark incomplete: ")
                if task_id is not None:
                    self.mark_task_incomplete(task_id)

            elif choice == "7":
                print("Goodbye!")
                sys.exit(0)

            else:
                print("Error: Invalid menu option. Please enter a number between 1-7.")


def main():
    """Entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
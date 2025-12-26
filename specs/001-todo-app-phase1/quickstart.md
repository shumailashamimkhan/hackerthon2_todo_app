# Quickstart: Todo App Phase I

## Running the Application

### Prerequisites
- Python 3.8 or higher

### Execution
1. Save the application code to `todo_app.py`
2. Run the application:
   ```bash
   python todo_app.py
   ```

## Using the Application

### Main Menu Options
When the application starts, you'll see a menu with the following options:

1. **Add Task** - Create a new todo item
   - Enter task description when prompted
   - Task will be assigned an auto-generated ID
   - Task status will be "Incomplete" by default

2. **View Task List** - See all tasks with their status
   - Displays all tasks with ID, description, and completion status
   - Shows message if no tasks exist

3. **Update Task** - Modify an existing task description
   - Enter the task ID when prompted
   - Enter the new task description
   - Validates that the ID exists and description is not empty

4. **Delete Task** - Remove a task from the list
   - Enter the task ID when prompted
   - Confirms deletion before removing
   - Validates that the ID exists

5. **Mark Task Complete** - Change task status to complete
   - Enter the task ID when prompted
   - Validates that the ID exists
   - Updates the task status to complete

6. **Mark Task Incomplete** - Change task status to incomplete
   - Enter the task ID when prompted
   - Validates that the ID exists
   - Updates the task status to incomplete

7. **Exit** - Quit the application
   - Safely exits the application
   - All data will be lost (in-memory only)

### Example Usage Session
```
Welcome to the Todo App!
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice: 1
Enter task description: Buy groceries
Task added successfully with ID 1

Enter your choice: 2
1. [ ] Buy groceries

Enter your choice: 5
Enter task ID to mark complete: 1
Task 1 marked as complete

Enter your choice: 2
1. [x] Buy groceries

Enter your choice: 7
Goodbye!
```

## Error Handling
- Invalid menu options will show an error message and return to the menu
- Invalid task IDs will show an error message
- Empty task descriptions will be rejected
- Empty task lists will show appropriate messaging
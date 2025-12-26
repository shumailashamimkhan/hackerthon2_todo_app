# Todo App - Phase I

A console-based todo application with in-memory storage, built as part of the "Evolution of Todo" project.

## Features

- Add tasks with descriptions
- View all tasks with their completion status
- Update task descriptions
- Delete tasks
- Mark tasks as complete/incomplete
- Menu-driven CLI interface
- In-memory storage (no persistence beyond runtime)

## Requirements

- Python 3.8 or higher

## Installation

No installation required. Simply run the Python script.

## Usage

```bash
python todo_app.py
```

The application will present a menu with the following options:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

## Project Structure

```
todo_app.py              # Main application file with CLI interface
tests/
├── test_todo_app.py     # Unit tests for core functionality
└── test_cli.py          # Integration tests for CLI interface
specs/001-todo-app-phase1/
├── spec.md              # Feature specification
├── plan.md              # Implementation plan
├── tasks.md             # Task breakdown
├── data-model.md        # Data model definition
├── research.md          # Research findings
├── quickstart.md        # Quickstart guide
└── contracts/           # Interface contracts
```

## Development

The application was developed following the Spec-Driven Development methodology:

1. **Specification**: Defined user stories and requirements
2. **Planning**: Determined technical approach and architecture
3. **Tasking**: Broke implementation into atomic tasks
4. **Implementation**: Developed the application following the task list
5. **Testing**: Created unit and integration tests

## Testing

Run the tests using pytest:

```bash
python -m pytest tests/ -v
```

## Architecture

- **Single-file application**: All functionality in todo_app.py for simplicity
- **In-memory storage**: Tasks stored in a Python list, lost on exit
- **Clean separation**: Data model, business logic, and CLI interface clearly separated
- **Error handling**: Comprehensive validation and error messages

## Phase I Scope

This is Phase I of the "Evolution of Todo" project with the following constraints:
- Single user only
- No persistence beyond runtime
- No databases or file storage
- No web components
- Menu-driven console interface only
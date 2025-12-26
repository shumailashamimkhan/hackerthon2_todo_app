# Data Model: Todo App Phase I

## Task Entity

### Attributes
- **ID**: Integer, unique, auto-incrementing starting from 1
  - Purpose: Unique identifier for each task
  - Constraints: Positive integer, unique within the application session
  - Generation: Automatically assigned when task is created

- **Description**: String
  - Purpose: Text description of the task
  - Constraints: Non-empty string, maximum 500 characters
  - Validation: Must not be empty or contain only whitespace

- **Status**: Boolean
  - Purpose: Indicates whether the task is complete or incomplete
  - Values: True (complete) or False (incomplete, default)
  - Default: False (incomplete)

### State Transitions
- New Task: Status initialized to False (incomplete)
- Mark Complete: Status changes from False to True
- Mark Incomplete: Status changes from True to False

### Validation Rules
1. Description must not be empty or contain only whitespace
2. ID must be a positive integer
3. ID must be unique within the current session
4. Status must be either True or False

### Data Structure Implementation
```python
from dataclasses import dataclass
from typing import List

@dataclass
class Task:
    id: int
    description: str
    status: bool = False  # Default to incomplete

# In-memory storage
tasks: List[Task] = []
```

### Relationships
- No relationships needed as this is a single-entity model for Phase I

## In-Memory Storage
- Tasks are stored in a Python list
- No persistence beyond application runtime
- Data is lost when application exits
- All operations are performed on the in-memory list
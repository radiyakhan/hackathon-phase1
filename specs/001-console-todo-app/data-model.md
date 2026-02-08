# Data Model: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-30
**Phase**: 1 - Data Design

## Entities

### Todo

**Purpose**: Represents a single task item with unique identifier, title, and completion status.

**Attributes**:

| Attribute | Type | Required | Constraints | Description |
|-----------|------|----------|-------------|-------------|
| id | int | Yes | Unique, auto-increment, > 0 | Unique identifier for the todo |
| title | str | Yes | 1-500 characters, non-empty | Task title text |
| completed | bool | Yes | Default: False | Completion status |

**Validation Rules**:
- Title must not be empty or whitespace-only
- Title length: 1-500 characters
- ID assigned automatically on creation (not user-provided)
- completed defaults to False on creation

**State Transitions**:
```
[Created] → completed=False (pending)
[Pending] → completed=True (mark complete)
[Complete] → completed=True (idempotent, no error)
```

**Relationships**: None (single entity model)

## Storage Schema

**In-Memory Structure**:
```python
# List of Todo objects
todos: List[Todo] = []

# ID counter for auto-increment
next_id: int = 1
```

**Operations**:
- **Create**: Append to list, increment counter
- **Read**: Linear search by ID or iterate all
- **Update**: Find by ID, modify in place
- **Delete**: Remove from list by ID
- **Filter**: Iterate and filter by completed status

**Complexity**:
- Create: O(1)
- Read by ID: O(n)
- Read all: O(n)
- Update: O(n)
- Delete: O(n)
- Filter: O(n)

*Note: O(n) acceptable for target scale (<100 todos)*

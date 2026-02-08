# Quickstart Guide: Console Todo Application

**Feature**: 001-console-todo-app
**Last Updated**: 2026-01-30

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

## Installation

1. **Clone or navigate to the repository**:
   ```bash
   cd /path/to/todo
   ```

2. **Install development dependencies** (for testing):
   ```bash
   pip install -r requirements-dev.txt
   ```

## Running the Application

**Start the application**:
```bash
python main.py
```

**Expected output**:
```
=== Todo Application ===
1. Add todo
2. View todos
3. Mark todo as complete
4. Update todo
5. Delete todo
6. Filter todos
7. Exit

Enter choice (1-7):
```

## Basic Usage

### Add a Todo
1. Select option `1`
2. Enter title: `Buy groceries`
3. Confirmation: `✓ Todo added successfully (ID: 1)`

### View All Todos
1. Select option `2`
2. See list:
   ```
   === All Todos ===
   [1] [ ] Buy groceries
   ```

### Mark Todo as Complete
1. Select option `3`
2. Enter ID: `1`
3. Confirmation: `✓ Todo 1 marked as complete`

### Update a Todo
1. Select option `4`
2. Enter ID: `1`
3. Enter new title: `Buy groceries and milk`
4. Confirmation: `✓ Todo 1 updated successfully`

### Delete a Todo
1. Select option `5`
2. Enter ID: `1`
3. Confirmation: `✓ Todo 1 deleted successfully`

### Filter Todos
1. Select option `6`
2. Choose filter:
   - `1` = All todos
   - `2` = Pending only
   - `3` = Completed only
3. See filtered list

### Exit
1. Select option `7`
2. Application closes with: `Goodbye!`

## Running Tests

**Run all tests**:
```bash
pytest
```

**Run with coverage**:
```bash
pytest --cov=src tests/
```

**Run specific test file**:
```bash
pytest tests/unit/test_todo.py
```

## Project Structure

```
todo/
├── src/
│   └── todo/
│       ├── __init__.py
│       ├── models.py            # Todo entity (id, title, completed)
│       ├── store.py             # In-memory TodoStore
│       ├── service.py           # TodoService (business logic)
│       └── cli.py               # Menu-driven CLI
├── tests/
│   ├── unit/                    # Unit tests
│   └── integration/             # Integration tests
├── main.py                      # Entry point
├── requirements-dev.txt         # Dev dependencies
└── README.md                    # Full documentation
```

## Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'src'`
**Solution**: Ensure you're running from the repository root directory

**Issue**: `python: command not found`
**Solution**: Use `python3` instead of `python` on some systems

**Issue**: Tests fail with import errors
**Solution**: Install pytest: `pip install pytest`

## Notes

- All data is stored in memory only
- Data is lost when the application exits (intentional for Phase I)
- No configuration files or external dependencies required
- Application runs in a loop until you select "Exit"

# CLI Interface Contract

**Feature**: 001-console-todo-app
**Date**: 2026-01-30
**Phase**: 1 - Interface Design

## Overview

Menu-driven console interface with numbered options. All interactions follow input → process → output pattern with clear feedback messages.

## Main Menu

**Display Format**:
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

**Input**: Single digit (1-7)
**Output**: Execute corresponding operation or display error for invalid input

## Operations

### 1. Add Todo

**Input Prompt**: `Enter todo title: `
**Input**: String (1-500 characters)
**Success Output**: `✓ Todo added successfully (ID: {id})`
**Error Output**:
- Empty input: `✗ Error: Title cannot be empty`
- Too long: `✗ Error: Title must be 500 characters or less`

### 2. View Todos

**Input**: None (automatic)
**Output Format** (with todos):
```
=== All Todos ===
[1] [ ] Buy groceries
[2] [✓] Complete project report
[3] [ ] Call dentist
```

**Output Format** (empty list):
```
=== All Todos ===
No todos found. Add one to get started!
```

**Legend**:
- `[ ]` = Pending
- `[✓]` = Complete
- `[ID]` = Todo identifier

### 3. Mark Todo as Complete

**Input Prompt**: `Enter todo ID to mark complete: `
**Input**: Integer (todo ID)
**Success Output**: `✓ Todo {id} marked as complete`
**Error Output**:
- Invalid ID: `✗ Error: Todo with ID {id} not found`
- Empty list: `✗ Error: No todos available`
- Non-numeric: `✗ Error: Please enter a valid number`

### 4. Update Todo

**Input Prompts**:
1. `Enter todo ID to update: `
2. `Enter new title: `

**Input**:
1. Integer (todo ID)
2. String (1-500 characters)

**Success Output**: `✓ Todo {id} updated successfully`
**Error Output**:
- Invalid ID: `✗ Error: Todo with ID {id} not found`
- Empty title: `✗ Error: Title cannot be empty`
- Too long: `✗ Error: Title must be 500 characters or less`
- Empty list: `✗ Error: No todos available`

### 5. Delete Todo

**Input Prompt**: `Enter todo ID to delete: `
**Input**: Integer (todo ID)
**Success Output**: `✓ Todo {id} deleted successfully`
**Error Output**:
- Invalid ID: `✗ Error: Todo with ID {id} not found`
- Empty list: `✗ Error: No todos available`
- Non-numeric: `✗ Error: Please enter a valid number`

### 6. Filter Todos

**Filter Menu**:
```
Filter by:
1. All todos
2. Pending only
3. Completed only

Enter choice (1-3):
```

**Input**: Single digit (1-3)
**Output**: Filtered list using same format as "View Todos"
**Error Output**: `✗ Error: Invalid choice. Please enter 1, 2, or 3`

### 7. Exit

**Input**: None (automatic)
**Output**: `Goodbye!`
**Action**: Terminate application

## Error Handling

**Invalid Menu Choice**:
- Input: Any value not 1-7
- Output: `✗ Error: Invalid choice. Please enter a number between 1 and 7`
- Action: Re-display menu

**Unexpected Errors**:
- Output: `✗ Error: An unexpected error occurred. Please try again.`
- Action: Return to main menu (do not crash)

## Display Conventions

- Success messages: Prefix with `✓`
- Error messages: Prefix with `✗`
- Section headers: Wrapped in `===`
- Status indicators: `[ ]` pending, `[✓]` complete
- Clear screen between operations: Optional (not required)
- Consistent spacing and alignment

## Input/Output Behavior

- All prompts end with `: ` (colon + space)
- All outputs end with newline
- Menu re-displays after each operation
- No timeout on user input
- Case-sensitive: No (menu choices are numeric)
- Whitespace handling: Strip leading/trailing whitespace from titles

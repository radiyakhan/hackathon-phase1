# Research: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-30
**Phase**: 0 - Technology Research and Decisions

## Technology Decisions

### Language and Version

**Decision**: Python 3.10+

**Rationale**:
- Constitution Phase I requirement
- Modern type hints support (PEP 604 union syntax)
- Pattern matching available (though not required for this simple app)
- Widely available across platforms
- No compatibility concerns for educational target audience

**Alternatives Considered**: None - Python specified in constitution for Phase I

### Dependencies

**Decision**: Python standard library only (no external dependencies)

**Rationale**:
- Constitution Phase I requires no external service dependencies
- Simplifies setup for educational audience
- All required functionality available in stdlib:
  - Data structures: list, dict
  - I/O: input(), print()
  - Type hints: typing module
- Reduces cognitive load for learners

**Alternatives Considered**: None - constitution constraint

### Storage Strategy

**Decision**: In-memory list with auto-incrementing integer IDs

**Rationale**:
- Constitution Phase I requires pure in-memory storage
- Python list provides O(1) append, O(n) search by ID
- Simple counter for ID generation
- No persistence needed (intentional for Phase I)
- Deterministic behavior for testing

**Alternatives Considered**:
- Dictionary with ID keys: Slightly faster lookup but list is simpler and sufficient for <100 items
- UUID for IDs: Overkill for single-session, in-memory app

### Testing Framework

**Decision**: pytest

**Rationale**:
- Industry standard for Python testing
- Simple, readable test syntax
- Good assertion introspection
- Supports both unit and integration tests
- Familiar to target audience (beginner-intermediate developers)

**Alternatives Considered**:
- unittest (stdlib): More verbose, less modern syntax
- No tests: Violates constitution Test-First principle

### CLI Interface Pattern

**Decision**: Menu-driven loop with numbered options

**Rationale**:
- Deterministic, predictable user flow
- Easy to test (input/output pairs)
- Familiar pattern for console applications
- Clear separation between menu logic and business logic
- Supports all required operations (add, view, update, delete, mark complete, filter)

**Alternatives Considered**:
- Command-line arguments (e.g., `todo add "task"`): Less interactive, harder for beginners
- REPL-style commands: More complex parsing, unnecessary for simple CRUD

### Code Organization

**Decision**: Layered architecture in single `todo` package with 4 modules

**Rationale**:
- Constitution requires separation of concerns
- Clear boundaries enable independent testing
- Single package structure keeps related code cohesive
- Modules:
  1. **models.py**: Data entities (Todo class)
  2. **store.py**: In-memory store (TodoStore)
  3. **service.py**: Business logic (TodoService with CRUD operations)
  4. **cli.py**: User interface (menu, input parsing, output formatting)
- Data flow: User Input → CLI → Service → Store → CLI Output
- Easy to extend in future phases (e.g., swap store implementation)

**Alternatives Considered**:
- Single file: Too simple, violates constitution modularity requirement
- More layers (repository pattern, etc.): Over-engineering for Phase I

### Type Hints Strategy

**Decision**: Type hints on all public functions and class methods

**Rationale**:
- Constitution Phase I requirement
- Improves code documentation
- Enables IDE autocomplete
- Catches type errors early
- Educational value for target audience

**Alternatives Considered**: None - constitution requirement

### Error Handling Strategy

**Decision**: Explicit validation with descriptive error messages

**Rationale**:
- Spec requires graceful error handling
- User-friendly messages for invalid operations
- No exceptions for user errors (return error messages instead)
- Exceptions only for programming errors
- Deterministic behavior for testing

**Alternatives Considered**:
- Exception-based: Less user-friendly, harder to test console output
- Silent failures: Violates spec requirement for clear feedback

## Summary

All technology decisions align with Phase I constitution requirements. No external dependencies, pure in-memory storage, modular architecture with clear separation of concerns. Simple, deterministic design suitable for educational purposes and test-first development.

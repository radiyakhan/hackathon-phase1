"""In-memory storage for todo items."""

from typing import List, Optional
from .models import Todo


class TodoStore:
    """Manages in-memory storage of todo items with auto-incrementing IDs."""

    def __init__(self):
        """Initialize the store with empty list and ID counter."""
        self._todos: List[Todo] = []
        self._next_id: int = 1

    def add(self, title: str) -> Todo:
        """
        Add a new todo to the store.

        Args:
            title: The title for the new todo

        Returns:
            The created Todo instance

        Raises:
            ValueError: If title validation fails
        """
        todo = Todo(id=self._next_id, title=title, completed=False)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Find a todo by its ID.

        Args:
            todo_id: The ID to search for

        Returns:
            The Todo instance if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def get_all(self) -> List[Todo]:
        """
        Get all todos in the store.

        Returns:
            List of all Todo instances
        """
        return self._todos.copy()

    def remove(self, todo_id: int) -> bool:
        """
        Remove a todo by its ID.

        Args:
            todo_id: The ID of the todo to remove

        Returns:
            True if todo was removed, False if not found
        """
        todo = self.get_by_id(todo_id)
        if todo:
            self._todos.remove(todo)
            return True
        return False

    def update(self, todo_id: int, title: Optional[str] = None,
               completed: Optional[bool] = None) -> bool:
        """
        Update a todo's attributes.

        Args:
            todo_id: The ID of the todo to update
            title: New title (if provided)
            completed: New completion status (if provided)

        Returns:
            True if todo was updated, False if not found

        Raises:
            ValueError: If title validation fails
        """
        todo = self.get_by_id(todo_id)
        if not todo:
            return False

        if title is not None:
            # Validate through Todo's validation logic
            todo.title = todo._validate_title(title)

        if completed is not None:
            todo.completed = completed

        return True

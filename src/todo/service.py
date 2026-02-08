"""Business logic layer for todo operations."""

from typing import List, Optional, Tuple
from .store import TodoStore
from .models import Todo


class TodoService:
    """Handles business logic for todo operations."""

    def __init__(self, store: TodoStore):
        """
        Initialize the service with a TodoStore.

        Args:
            store: The TodoStore instance to use for data operations
        """
        self.store = store

    def add_todo(self, title: str) -> Tuple[bool, str, Optional[Todo]]:
        """
        Add a new todo with validation.

        Args:
            title: The title for the new todo

        Returns:
            Tuple of (success: bool, message: str, todo: Optional[Todo])
        """
        try:
            todo = self.store.add(title)
            return (True, f"[+] Todo added successfully (ID: {todo.id})", todo)
        except ValueError as e:
            return (False, f"[!] Error: {str(e)}", None)

    def list_todos(self) -> List[Todo]:
        """
        Get all todos.

        Returns:
            List of all Todo instances
        """
        return self.store.get_all()

    def mark_complete(self, todo_id: int) -> Tuple[bool, str]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            Tuple of (success: bool, message: str)
        """
        if not self.store.get_all():
            return (False, "[!] Error: No todos available")

        try:
            todo_id_int = int(todo_id)
        except (ValueError, TypeError):
            return (False, "[!] Error: Please enter a valid number")

        success = self.store.update(todo_id_int, completed=True)
        if success:
            return (True, f"[+] Todo {todo_id_int} marked as complete")
        else:
            return (False, f"[!] Error: Todo with ID {todo_id_int} not found")

    def update_todo(self, todo_id: int, new_title: str) -> Tuple[bool, str]:
        """
        Update a todo's title.

        Args:
            todo_id: The ID of the todo to update
            new_title: The new title

        Returns:
            Tuple of (success: bool, message: str)
        """
        if not self.store.get_all():
            return (False, "[!] Error: No todos available")

        try:
            todo_id_int = int(todo_id)
        except (ValueError, TypeError):
            return (False, "[!] Error: Please enter a valid number")

        try:
            success = self.store.update(todo_id_int, title=new_title)
            if success:
                return (True, f"[+] Todo {todo_id_int} updated successfully")
            else:
                return (False, f"[!] Error: Todo with ID {todo_id_int} not found")
        except ValueError as e:
            return (False, f"[!] Error: {str(e)}")

    def delete_todo(self, todo_id: int) -> Tuple[bool, str]:
        """
        Delete a todo.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            Tuple of (success: bool, message: str)
        """
        if not self.store.get_all():
            return (False, "[!] Error: No todos available")

        try:
            todo_id_int = int(todo_id)
        except (ValueError, TypeError):
            return (False, "[!] Error: Please enter a valid number")

        success = self.store.remove(todo_id_int)
        if success:
            return (True, f"[+] Todo {todo_id_int} deleted successfully")
        else:
            return (False, f"[!] Error: Todo with ID {todo_id_int} not found")

    def list_todos_filtered(self, filter_type: str) -> List[Todo]:
        """
        Get filtered todos by completion status.

        Args:
            filter_type: 'all', 'pending', or 'completed'

        Returns:
            List of filtered Todo instances
        """
        all_todos = self.store.get_all()

        if filter_type == 'pending':
            return [todo for todo in all_todos if not todo.completed]
        elif filter_type == 'completed':
            return [todo for todo in all_todos if todo.completed]
        else:  # 'all'
            return all_todos

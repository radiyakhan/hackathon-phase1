"""Todo model for the console todo application."""

from typing import Optional


class Todo:
    """Represents a single todo item with id, title, and completion status."""

    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Initialize a Todo instance.

        Args:
            id: Unique identifier for the todo
            title: Task title text (1-500 characters)
            completed: Completion status (default: False)

        Raises:
            ValueError: If title is invalid (empty, whitespace-only, or too long)
        """
        self.id = id
        self.title = self._validate_title(title)
        self.completed = completed

    def _validate_title(self, title: str) -> str:
        """
        Validate and clean the title.

        Args:
            title: The title to validate

        Returns:
            Cleaned title with stripped whitespace

        Raises:
            ValueError: If title is empty, whitespace-only, or exceeds 500 characters
        """
        if not isinstance(title, str):
            raise ValueError("Title must be a string")

        # Strip leading/trailing whitespace
        cleaned_title = title.strip()

        # Check if empty after stripping
        if not cleaned_title:
            raise ValueError("Title cannot be empty or whitespace-only")

        # Check length constraint
        if len(cleaned_title) > 500:
            raise ValueError("Title must be 500 characters or less")

        return cleaned_title

    def __repr__(self) -> str:
        """Return string representation of Todo."""
        status = "X" if self.completed else " "
        return f"Todo(id={self.id}, title='{self.title}', completed={self.completed})"

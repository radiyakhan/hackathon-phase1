"""Main entry point for the console todo application."""

from src.todo.store import TodoStore
from src.todo.service import TodoService
from src.todo.cli import CLI


def main():
    """Initialize and run the todo application."""
    # Create instances
    store = TodoStore()
    service = TodoService(store)
    cli = CLI(service)

    # Run the application
    cli.run()


if __name__ == "__main__":
    main()

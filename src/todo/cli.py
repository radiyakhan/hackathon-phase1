"""Command-line interface for the todo application."""

from typing import List
from .service import TodoService
from .models import Todo


class CLI:
    """Handles command-line interface and user interactions."""

    def __init__(self, service: TodoService):
        """
        Initialize the CLI with a TodoService.

        Args:
            service: The TodoService instance for business logic
        """
        self.service = service

    def display_menu(self) -> None:
        """Display the main menu options."""
        print("\n=== Todo Application ===")
        print("1. Add todo")
        print("2. View todos")
        print("3. Mark todo as complete")
        print("4. Update todo")
        print("5. Delete todo")
        print("6. Filter todos")
        print("7. Exit")

    def format_todo_list(self, todos: List[Todo], title: str = "All Todos") -> None:
        """
        Format and display a list of todos.

        Args:
            todos: List of Todo instances to display
            title: Header title for the list
        """
        print(f"\n=== {title} ===")
        if not todos:
            print("No todos found. Add one to get started!")
        else:
            for todo in todos:
                status = "X" if todo.completed else " "
                print(f"[{todo.id}] [{status}] {todo.title}")

    def handle_add_todo(self) -> None:
        """Handle adding a new todo."""
        title = input("Enter todo title: ")
        success, message, _ = self.service.add_todo(title)
        print(message)

    def handle_view_todos(self) -> None:
        """Handle viewing all todos."""
        todos = self.service.list_todos()
        self.format_todo_list(todos)

    def handle_mark_complete(self) -> None:
        """Handle marking a todo as complete."""
        todo_id_str = input("Enter todo ID to mark complete: ")
        try:
            todo_id = int(todo_id_str)
            success, message = self.service.mark_complete(todo_id)
            print(message)
        except ValueError:
            print("[!] Error: Please enter a valid number")

    def handle_update_todo(self) -> None:
        """Handle updating a todo's title."""
        todo_id_str = input("Enter todo ID to update: ")
        try:
            todo_id = int(todo_id_str)
        except ValueError:
            print("[!] Error: Please enter a valid number")
            return

        new_title = input("Enter new title: ")

        # Validate title length
        if len(new_title.strip()) > 500:
            print("[!] Error: Title must be 500 characters or less")
            return

        success, message = self.service.update_todo(todo_id, new_title)
        print(message)

    def handle_delete_todo(self) -> None:
        """Handle deleting a todo."""
        todo_id_str = input("Enter todo ID to delete: ")
        try:
            todo_id = int(todo_id_str)
            success, message = self.service.delete_todo(todo_id)
            print(message)
        except ValueError:
            print("[!] Error: Please enter a valid number")

    def display_filter_menu(self) -> None:
        """Display the filter menu options."""
        print("\nFilter by:")
        print("1. All todos")
        print("2. Pending only")
        print("3. Completed only")

    def handle_filter_todos(self) -> None:
        """Handle filtering todos by status."""
        self.display_filter_menu()
        choice = input("\nEnter choice (1-3): ")

        filter_map = {
            '1': ('all', 'All Todos'),
            '2': ('pending', 'Pending Todos'),
            '3': ('completed', 'Completed Todos')
        }

        if choice in filter_map:
            filter_type, title = filter_map[choice]
            todos = self.service.list_todos_filtered(filter_type)

            # Add specific empty messages for filtered views
            if not todos:
                if filter_type == 'pending':
                    print("\n=== Pending Todos ===")
                    print("No pending todos found.")
                elif filter_type == 'completed':
                    print("\n=== Completed Todos ===")
                    print("No completed todos found.")
                else:
                    self.format_todo_list(todos, title)
            else:
                self.format_todo_list(todos, title)
        else:
            print("[!] Error: Invalid choice. Please enter 1, 2, or 3")

    def run(self) -> None:
        """Main application loop."""
        while True:
            self.display_menu()
            choice = input("\nEnter choice (1-7): ")

            if choice == '1':
                self.handle_add_todo()
            elif choice == '2':
                self.handle_view_todos()
            elif choice == '3':
                self.handle_mark_complete()
            elif choice == '4':
                self.handle_update_todo()
            elif choice == '5':
                self.handle_delete_todo()
            elif choice == '6':
                self.handle_filter_todos()
            elif choice == '7':
                print("Goodbye!")
                break
            else:
                print("[!] Error: Invalid choice. Please enter a number between 1 and 7")

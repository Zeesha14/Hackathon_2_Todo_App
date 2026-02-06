"""
CLI Interface - Handles user input/output and command parsing.
"""


class CLIInterface:
    """Command-line interface for the Todo application."""

    def __init__(self, todo_service):
        """
        Initialize the CLI with a TodoService instance.

        Args:
            todo_service: The TodoService instance to use
        """
        self.service = todo_service

    def show_welcome(self):
        """Display welcome message."""
        print("\n" + "="*50)
        print("Welcome to the Todo App!")
        print("="*50)
        print("Type 'help' to see available commands\n")

    def show_help(self):
        """Display available commands."""
        print("\nAvailable Commands:")
        print("  add <todo description>     - Add a new todo item")
        print("  list                       - View all todo items")
        print("  view                       - View all todo items")
        print("  complete <id>              - Mark a todo as complete")
        print("  update <id> <new text>     - Update a todo description")
        print("  delete <id>                - Delete a todo item")
        print("  help                       - Show this help message")
        print("  quit                       - Exit the application")
        print("  exit                       - Exit the application")
        print()

    def parse_command(self, user_input: str):
        """
        Parse and execute user command.

        Args:
            user_input: The raw user input string

        Returns:
            True to continue, False to exit
        """
        if not user_input or not user_input.strip():
            return True

        parts = user_input.strip().split(maxsplit=1)
        command = parts[0].lower()

        try:
            if command == "add":
                self._handle_add(parts)
            elif command in ["list", "view"]:
                self._handle_list()
            elif command == "complete":
                self._handle_complete(parts)
            elif command == "update":
                self._handle_update(parts)
            elif command == "delete":
                self._handle_delete(parts)
            elif command == "help":
                self.show_help()
            elif command in ["quit", "exit"]:
                return False
            else:
                print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: An unexpected error occurred: {e}")

        return True

    def _handle_add(self, parts):
        """Handle the 'add' command."""
        if len(parts) < 2:
            print("Error: Please provide a todo description. Usage: add <description>")
            return

        title = parts[1]
        todo_id = self.service.add_todo(title)
        print(f'Added: "{title}" (ID: {todo_id})')

    def _handle_list(self):
        """Handle the 'list' or 'view' command."""
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos found. Add one with: add <description>")
            return

        print("\nTodos:")
        for todo in todos:
            status = "x" if todo.completed else " "
            print(f"{todo.id}. [{status}] {todo.title}")
        print()

    def _handle_complete(self, parts):
        """Handle the 'complete' command."""
        if len(parts) < 2:
            print("Error: Please provide a todo ID. Usage: complete <id>")
            return

        try:
            todo_id = int(parts[1])
        except ValueError:
            print("Error: Todo ID must be a number")
            return

        if self.service.mark_complete(todo_id):
            print(f"Todo {todo_id} marked as complete")
        else:
            print(f"Error: Todo with ID {todo_id} not found")

    def _handle_update(self, parts):
        """Handle the 'update' command."""
        if len(parts) < 2:
            print("Error: Please provide todo ID and new description. Usage: update <id> <new description>")
            return

        # Split into ID and new title
        update_parts = parts[1].split(maxsplit=1)
        if len(update_parts) < 2:
            print("Error: Please provide both ID and new description. Usage: update <id> <new description>")
            return

        try:
            todo_id = int(update_parts[0])
        except ValueError:
            print("Error: Todo ID must be a number")
            return

        new_title = update_parts[1]

        if self.service.update_todo(todo_id, new_title):
            print(f"Todo {todo_id} updated to: \"{new_title}\"")
        else:
            print(f"Error: Todo with ID {todo_id} not found")

    def _handle_delete(self, parts):
        """Handle the 'delete' command."""
        if len(parts) < 2:
            print("Error: Please provide a todo ID. Usage: delete <id>")
            return

        try:
            todo_id = int(parts[1])
        except ValueError:
            print("Error: Todo ID must be a number")
            return

        if self.service.delete_todo(todo_id):
            print(f"Todo {todo_id} deleted")
        else:
            print(f"Error: Todo with ID {todo_id} not found")

    def get_input(self) -> str:
        """
        Get user input with prompt.

        Returns:
            User input string
        """
        try:
            return input("> ")
        except (EOFError, KeyboardInterrupt):
            return "quit"

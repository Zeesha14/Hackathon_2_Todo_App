"""
TodoService - Business logic layer for todo operations.
"""

from models.todo import TodoStore


class TodoService:
    """Service layer for managing todo operations with validation and error handling."""

    def __init__(self):
        """Initialize the service with an in-memory store."""
        self._store = TodoStore()

    def add_todo(self, title: str) -> int:
        """
        Add a new todo item.

        Args:
            title: The todo description

        Returns:
            ID of the newly created todo

        Raises:
            ValueError: If title is empty or exceeds 500 characters
        """
        # Validation
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty")

        title = title.strip()

        if len(title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")

        todo = self._store.add(title)
        return todo.id

    def get_all_todos(self) -> list:
        """
        Retrieve all todos.

        Returns:
            List of all Todo objects
        """
        return self._store.get_all()

    def get_todo_by_id(self, todo_id: int):
        """
        Retrieve a specific todo by ID.

        Args:
            todo_id: The ID to search for

        Returns:
            Todo object if found, None otherwise
        """
        return self._store.get_by_id(todo_id)

    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """
        Update the title of an existing todo.

        Args:
            todo_id: The ID of the todo to update
            new_title: The new title

        Returns:
            True if successful, False if todo not found

        Raises:
            ValueError: If new_title is empty or exceeds 500 characters
        """
        # Validation
        if not new_title or not new_title.strip():
            raise ValueError("Todo title cannot be empty")

        new_title = new_title.strip()

        if len(new_title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")

        todo = self._store.get_by_id(todo_id)
        if todo:
            todo.title = new_title
            return True
        return False

    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if successful, False if todo not found
        """
        todo = self._store.get_by_id(todo_id)
        if todo:
            todo.completed = True
            return True
        return False

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if successful, False if todo not found
        """
        return self._store.remove(todo_id)

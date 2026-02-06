"""
Todo Model - Represents a task item with id, title, and completion status.
"""

class Todo:
    """A todo item with unique ID, title, and completion status."""

    def __init__(self, todo_id: int, title: str, completed: bool = False):
        """
        Initialize a Todo item.

        Args:
            todo_id: Unique identifier for the todo
            title: Description of the task
            completed: Whether the task is completed (default: False)
        """
        self.id = todo_id
        self.title = title
        self.completed = completed

    def __repr__(self):
        status = "✓" if self.completed else " "
        return f"Todo(id={self.id}, title='{self.title}', completed={self.completed})"

    def __str__(self):
        status = "x" if self.completed else " "
        return f"{self.id}. [{status}] {self.title}"


class TodoStore:
    """In-memory storage for todo items using a list structure."""

    def __init__(self):
        """Initialize an empty todo store."""
        self._todos = []
        self._next_id = 1

    def add(self, title: str) -> Todo:
        """
        Add a new todo to the store.

        Args:
            title: The todo description

        Returns:
            The newly created Todo object
        """
        todo = Todo(self._next_id, title)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get_all(self) -> list:
        """
        Get all todos.

        Returns:
            List of all Todo objects
        """
        return self._todos.copy()

    def get_by_id(self, todo_id: int):
        """
        Get a todo by its ID.

        Args:
            todo_id: The ID to search for

        Returns:
            Todo object if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def remove(self, todo_id: int) -> bool:
        """
        Remove a todo by ID.

        Args:
            todo_id: The ID of the todo to remove

        Returns:
            True if removed, False if not found
        """
        todo = self.get_by_id(todo_id)
        if todo:
            self._todos.remove(todo)
            return True
        return False

    def count(self) -> int:
        """Return the number of todos in the store."""
        return len(self._todos)

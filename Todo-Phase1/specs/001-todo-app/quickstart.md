# Quickstart Guide: In-Memory Python Console Todo App (Phase I)

## Prerequisites
- Python 3.13+ installed
- UV package manager installed

## Setup
1. Clone or navigate to the project directory
2. Install dependencies: `uv sync` (if using uv.lock file) or simply run with Python
3. Ensure Python 3.13+ is available in your environment

## Running the Application
```bash
python src/main.py
```

## Available Commands
Once the application is running, use these commands:

- `add <todo description>` - Add a new todo item
  Example: `add Buy groceries`
- `list` or `view` - View all todo items
  Example: `list`
- `complete <id>` - Mark a todo as complete
  Example: `complete 1`
- `update <id> <new description>` - Update a todo description
  Example: `update 1 Buy weekly groceries`
- `delete <id>` - Delete a todo item
  Example: `delete 1`
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Sample Session
```
==================================================
Welcome to the Todo App!
==================================================
Type 'help' to see available commands

> add Buy groceries
Added: "Buy groceries" (ID: 1)
> add Walk the dog
Added: "Walk the dog" (ID: 2)
> list

Todos:
1. [ ] Buy groceries
2. [ ] Walk the dog

> complete 1
Todo 1 marked as complete
> list

Todos:
1. [x] Buy groceries
2. [ ] Walk the dog

> update 2 Walk the dog in the park
Todo 2 updated to: "Walk the dog in the park"
> list

Todos:
1. [x] Buy groceries
2. [ ] Walk the dog in the park

> delete 1
Todo 1 deleted
> help

Available Commands:
  add <todo description>     - Add a new todo item
  list                       - View all todo items
  view                       - View all todo items
  complete <id>              - Mark a todo as complete
  update <id> <new text>     - Update a todo description
  delete <id>                - Delete a todo item
  help                       - Show this help message
  quit                       - Exit the application
  exit                       - Exit the application

> quit

Goodbye!
```

## Troubleshooting
- If you get an error about Python version, ensure you're using Python 3.13+
- Invalid IDs will show an error message
- Empty commands or malformed syntax will show help text
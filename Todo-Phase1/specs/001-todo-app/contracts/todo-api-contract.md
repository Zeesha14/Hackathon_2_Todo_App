# Todo API Contract: In-Memory Python Console Todo App (Phase I)

## Overview
This document defines the internal API contracts for the console-based todo application. Since this is a console application without external interfaces, the contracts define the internal interfaces between components.

## Service Layer Interface

### TodoService Class
The central service that manages all todo operations.

#### Methods

**add_todo(title: str) -> int**
- Purpose: Add a new todo item
- Parameters: title (string, required)
- Returns: ID of the newly created todo (integer)
- Errors: ValueError if title is empty
- Side effects: Modifies in-memory store

**get_all_todos() -> List[Todo]**
- Purpose: Retrieve all todos
- Parameters: None
- Returns: List of all Todo objects
- Errors: None
- Side effects: None

**get_todo_by_id(todo_id: int) -> Optional[Todo]**
- Purpose: Retrieve a specific todo by ID
- Parameters: todo_id (integer, required)
- Returns: Todo object if found, None otherwise
- Errors: None
- Side effects: None

**update_todo(todo_id: int, new_title: str) -> bool**
- Purpose: Update the title of an existing todo
- Parameters: todo_id (integer, required), new_title (string, required)
- Returns: True if successful, False if todo not found
- Errors: ValueError if new_title is empty
- Side effects: Modifies in-memory store

**mark_complete(todo_id: int) -> bool**
- Purpose: Mark a todo as complete
- Parameters: todo_id (integer, required)
- Returns: True if successful, False if todo not found
- Errors: None
- Side effects: Modifies in-memory store

**delete_todo(todo_id: int) -> bool**
- Purpose: Delete a todo by ID
- Parameters: todo_id (integer, required)
- Returns: True if successful, False if todo not found
- Errors: None
- Side effects: Modifies in-memory store

## Data Transfer Objects

### Todo Object
- id: integer (read-only, auto-generated)
- title: string (read-write)
- completed: boolean (read-write)

## CLI Interface Contract

### Input Commands
The CLI accepts the following commands:

**"add <title>"** → Calls add_todo(title)
**"list" or "view"** → Calls get_all_todos()
**"complete <id>"** → Calls mark_complete(id)
**"update <id> <new_title>"** → Calls update_todo(id, new_title)
**"delete <id>"** → Calls delete_todo(id)
**"help"** → Displays help text
**"quit" or "exit"** → Exits the application

### Output Format
- Success messages: "Operation successful" with relevant details
- Error messages: Clear error description prefixed with "Error:"
- Todo listings: Display all todos with ID, status indicator [ ], and title

## Validation Rules
- Todo titles must be non-empty strings
- Todo IDs must be positive integers
- Operations on non-existent IDs return appropriate error indicators
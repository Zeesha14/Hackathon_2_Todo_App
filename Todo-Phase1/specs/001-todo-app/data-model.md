# Data Model: In-Memory Python Console Todo App (Phase I)

## Todo Entity

**Name**: Todo
**Description**: Represents a task that needs to be completed by the user

### Fields
- **id**: Integer (unique, sequential, starting from 1)
  - Purpose: Unique identifier for the todo item
  - Constraints: Positive integer, auto-assigned
- **title**: String (required)
  - Purpose: Description of the task to be completed
  - Constraints: Non-empty, max 500 characters
- **completed**: Boolean (default: False)
  - Purpose: Indicates whether the task has been completed
  - Constraints: True or False only

### Relationships
- No external relationships (self-contained entity)

### Validation Rules
- Title must be provided and not empty
- Title must be no longer than 500 characters
- ID must be a positive integer
- Completed status must be boolean

### State Transitions
- Initial state: completed = False
- Transition 1: Incomplete → Complete (when user marks as complete)
- Transition 2: Complete → Incomplete (when user marks as incomplete, if feature is implemented)

## In-Memory Store

### Structure
- **Type**: Python list of Todo objects
- **Access Pattern**: Index-based (list index + 1 corresponds to Todo.id)
- **Operations**: Add, Remove, Update, Iterate

### Characteristics
- Volatile: Data is lost when application terminates
- Single-session: Data is accessible only within the current application run
- Thread-safe consideration: Not required as this is single-user, single-threaded application
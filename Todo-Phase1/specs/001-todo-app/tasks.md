---
description: "Task list for In-Memory Python Console Todo App (Phase I)"
---

# Tasks: In-Memory Python Console Todo App (Phase I)

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Project root**: `src/` directory will be created
- **Models**: `src/models/`
- **Services**: `src/services/`
- **CLI**: `src/cli/`
- **Main entry point**: `src/main.py`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure with src/ directory
- [x] T002 Create src/models/ directory for data structures
- [x] T003 Create src/services/ directory for business logic
- [x] T004 Create src/cli/ directory for user interface

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Define Todo model in src/models/todo.py with id, title, completed fields
- [x] T006 Create in-memory store in src/models/todo.py using list structure
- [x] T007 Implement TodoService class in src/services/todo_service.py
- [x] T008 Add basic error handling and validation in src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their in-memory list so they can track tasks they need to complete

**Independent Test**: The application allows users to input new todo items through the console interface and displays confirmation that the item was added to the list.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add_todo method in src/services/todo_service.py
- [x] T010 [P] [US1] Implement CLI command parsing for 'add' in src/cli/cli_interface.py
- [x] T011 [US1] Implement CLI output for add confirmation in src/cli/cli_interface.py
- [x] T012 [US1] Connect 'add' command to TodoService in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View All Todo Items (Priority: P1)

**Goal**: Allow users to view all their current todo items to see what tasks they have pending

**Independent Test**: The application displays all current todo items in a readable format when requested through the console interface.

### Implementation for User Story 2

- [x] T013 [P] [US2] Implement get_all_todos method in src/services/todo_service.py
- [x] T014 [P] [US2] Implement CLI command parsing for 'view/list' in src/cli/cli_interface.py
- [x] T015 [US2] Implement CLI output formatting for todo list in src/cli/cli_interface.py
- [x] T016 [US2] Connect 'view/list' command to TodoService in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P2)

**Goal**: Enable users to mark completed tasks so they can track their progress and filter out finished work

**Independent Test**: The application updates the status of a specific todo item to "complete" when requested and reflects this change when viewing the list.

### Implementation for User Story 3

- [x] T017 [P] [US3] Implement mark_complete method in src/services/todo_service.py
- [x] T018 [P] [US3] Implement CLI command parsing for 'complete' in src/cli/cli_interface.py
- [x] T019 [US3] Implement CLI output for complete confirmation in src/cli/cli_interface.py
- [x] T020 [US3] Connect 'complete' command to TodoService in src/main.py

**Checkpoint**: User Stories 1, 2, and 3 all work independently

---
## Phase 6: User Story 4 - Update Todo Item (Priority: P2)

**Goal**: Allow users to modify an existing todo item when their task details change or they need to update the description

**Independent Test**: The application allows users to modify the text of an existing todo item by referencing its ID and saves the changes.

### Implementation for User Story 4

- [x] T021 [P] [US4] Implement update_todo method in src/services/todo_service.py
- [x] T022 [P] [US4] Implement CLI command parsing for 'update' in src/cli/cli_interface.py
- [x] T023 [US4] Implement CLI output for update confirmation in src/cli/cli_interface.py
- [x] T024 [US4] Connect 'update' command to TodoService in src/main.py

**Checkpoint**: User Stories 1, 2, 3, and 4 all work independently

---
## Phase 7: User Story 5 - Delete Todo Item (Priority: P3)

**Goal**: Provide users the ability to remove obsolete or unnecessary todo items from their list

**Independent Test**: The application removes a specific todo item from the in-memory list when requested and confirms the deletion.

### Implementation for User Story 5

- [x] T025 [P] [US5] Implement delete_todo method in src/services/todo_service.py
- [x] T026 [P] [US5] Implement CLI command parsing for 'delete' in src/cli/cli_interface.py
- [x] T027 [US5] Implement CLI output for delete confirmation in src/cli/cli_interface.py
- [x] T028 [US5] Connect 'delete' command to TodoService in src/main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: CLI Enhancement and Menu Loop

**Goal**: Create a complete CLI interface with menu loop and help functionality

### Implementation

- [x] T029 Create main menu loop in src/main.py with continuous input processing
- [x] T030 [P] Implement 'help' command in src/cli/cli_interface.py
- [x] T031 [P] Implement 'quit/exit' command in src/cli/cli_interface.py
- [x] T032 Implement error handling for invalid commands in src/cli/cli_interface.py
- [x] T033 Add input validation for todo IDs and titles in src/cli/cli_interface.py

**Checkpoint**: Complete console application ready for use

---
## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T034 [P] Add proper imports and error handling throughout all modules
- [x] T035 Add docstrings and comments for all classes and methods
- [x] T036 Test complete application flow manually using quickstart guide
- [x] T037 Final code review and formatting cleanup
- [x] T038 Update quickstart guide with actual command outputs

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **CLI Enhancement (Phase 8)**: Depends on all user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories and CLI enhancements being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with other stories but should be independently testable

### Within Each User Story

- Models and Services are prerequisites for CLI implementation
- Core implementation before integration
- Story complete before moving to CLI enhancement phase

### Parallel Opportunities

- All Setup tasks can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members
- Models and Services within a story marked [P] can run in parallel

---
## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Implement add_todo method in src/services/todo_service.py"
Task: "Implement CLI command parsing for 'add' in src/cli/cli_interface.py"
```

---
## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Todo)
4. Complete Phase 4: User Story 2 (View Todos)
5. Complete Phase 8: CLI Enhancement and Menu Loop
6. **STOP and VALIDATE**: Test Add and View functionality independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 + 2 → Test Add/View independently → Deploy/Demo (MVP!)
3. Add User Story 3 → Test Mark Complete independently → Deploy/Demo
4. Add User Story 4 → Test Update independently → Deploy/Demo
5. Add User Story 5 → Test Delete independently → Deploy/Demo
6. Add CLI enhancements → Full application ready → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Stories 1 & 2 (Add/View functionality)
   - Developer B: User Story 3 (Complete functionality)
   - Developer C: User Story 4 (Update functionality)
   - Developer D: User Story 5 (Delete functionality)
3. CLI Enhancement and polish done after all stories are complete
4. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
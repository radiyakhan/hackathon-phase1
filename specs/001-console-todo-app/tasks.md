---

description: "Task list for Console Todo Application implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-interface.md

**Tests**: Tests are NOT included in this task list as they were not explicitly requested in the specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/todo/`, `tests/` at repository root
- Paths use the single-package structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure (src/todo/, tests/unit/, tests/integration/)
- [x] T002 Create requirements-dev.txt with pytest dependency
- [x] T003 [P] Create src/todo/__init__.py as empty package marker
- [x] T004 [P] Create README.md with project overview and setup instructions
- [x] T005 [P] Create .gitignore for Python (\_\_pycache\_\_, .pytest_cache, *.pyc)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Todo model class in src/todo/models.py with id, title, completed attributes
- [x] T007 Add validation to Todo model (title 1-500 chars, non-empty, strip whitespace)
- [x] T008 Create TodoStore class in src/todo/store.py with in-memory list and ID counter
- [x] T009 Implement TodoStore.add() method to append todo and auto-increment ID
- [x] T010 Implement TodoStore.get_by_id() method for finding todos by ID
- [x] T011 Implement TodoStore.get_all() method to return all todos
- [x] T012 Implement TodoStore.remove() method to delete todo by ID

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view their complete list

**Independent Test**: Launch app, add 2-3 todos with different titles, view list, verify all items appear with correct IDs and titles

### Implementation for User Story 1

- [x] T013 [US1] Create TodoService class in src/todo/service.py with TodoStore dependency
- [x] T014 [US1] Implement TodoService.add_todo(title) method with validation and error handling
- [x] T015 [US1] Implement TodoService.list_todos() method returning all todos
- [x] T016 [US1] Create CLI class in src/todo/cli.py with TodoService dependency
- [x] T017 [US1] Implement CLI.display_menu() showing 7 menu options
- [x] T018 [US1] Implement CLI.handle_add_todo() for option 1 (prompt for title, call service, show confirmation)
- [x] T019 [US1] Implement CLI.handle_view_todos() for option 2 (call service, format output with [ID] [ ] title)
- [x] T020 [US1] Implement CLI.format_todo_list() helper to display todos with status indicators
- [x] T021 [US1] Implement CLI.run() main loop (display menu, get input, route to handlers, handle exit)
- [x] T022 [US1] Create main.py entry point that instantiates store, service, cli and calls cli.run()
- [x] T023 [US1] Add error handling for invalid menu choices in CLI.run()
- [x] T024 [US1] Add error handling for empty list display in CLI.handle_view_todos()

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add and view todos.

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete and see visual distinction between pending and completed items

**Independent Test**: Add several todos, mark specific ones complete, view list, verify completed items show [✓] indicator

### Implementation for User Story 2

- [x] T025 [US2] Implement TodoStore.update() method to modify todo by ID
- [x] T026 [US2] Implement TodoService.mark_complete(todo_id) method with validation
- [x] T027 [US2] Add error handling in TodoService.mark_complete() for invalid IDs and empty list
- [x] T028 [US2] Implement CLI.handle_mark_complete() for option 3 (prompt for ID, call service, show confirmation)
- [x] T029 [US2] Update CLI.format_todo_list() to show [✓] for completed, [ ] for pending
- [x] T030 [US2] Add idempotent handling (marking already-complete todo doesn't error)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add, view, and mark todos complete.

---

## Phase 5: User Story 3 - Update Todo Details (Priority: P3)

**Goal**: Enable users to update todo titles for corrections and refinements

**Independent Test**: Add a todo, update its title, view list, verify change persisted and other todos unchanged

### Implementation for User Story 3

- [x] T031 [US3] Implement TodoService.update_todo(todo_id, new_title) method with validation
- [x] T032 [US3] Add error handling in TodoService.update_todo() for invalid IDs, empty titles, and empty list
- [x] T033 [US3] Implement CLI.handle_update_todo() for option 4 (prompt for ID and new title, call service, show confirmation)
- [x] T034 [US3] Add title length validation (1-500 chars) in CLI.handle_update_todo()

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, mark complete, and update todos.

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Enable users to delete irrelevant todos to keep list clean

**Independent Test**: Add several todos, delete specific ones, view list, verify deleted items removed and order maintained

### Implementation for User Story 4

- [x] T035 [US4] Implement TodoService.delete_todo(todo_id) method with validation
- [x] T036 [US4] Add error handling in TodoService.delete_todo() for invalid IDs and empty list
- [x] T037 [US4] Implement CLI.handle_delete_todo() for option 5 (prompt for ID, call service, show confirmation)
- [x] T038 [US4] Verify TodoStore.remove() maintains list order after deletion

**Checkpoint**: At this point, User Stories 1-4 should all work independently. Users can perform full CRUD operations.

---

## Phase 7: User Story 5 - View Filtered Todos (Priority: P5)

**Goal**: Enable users to filter todos by completion status for better focus

**Independent Test**: Add mix of complete and pending todos, request filtered views, verify only requested items appear

### Implementation for User Story 5

- [x] T039 [US5] Implement TodoService.list_todos_filtered(filter_type) method supporting 'all', 'pending', 'completed'
- [x] T040 [US5] Add logic to filter todos by completed status in TodoService.list_todos_filtered()
- [x] T041 [US5] Implement CLI.display_filter_menu() showing filter options (1=all, 2=pending, 3=completed)
- [x] T042 [US5] Implement CLI.handle_filter_todos() for option 6 (show filter menu, get choice, call service, display results)
- [x] T043 [US5] Add error handling for invalid filter choices in CLI.handle_filter_todos()
- [x] T044 [US5] Add empty result messages for filtered views (e.g., "No completed todos found")

**Checkpoint**: All user stories should now be independently functional. Application has complete feature set.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T045 [P] Add type hints to all public methods in models.py, store.py, service.py, cli.py
- [x] T046 [P] Add docstrings to all classes and public methods
- [x] T047 Update README.md with complete usage examples for all 7 menu options
- [x] T048 Add input validation for non-numeric menu choices in CLI.run()
- [x] T049 Add input validation for non-numeric todo IDs in all CLI handlers
- [x] T050 Verify PEP 8 compliance across all source files
- [x] T051 Test full workflow per quickstart.md (add 3, mark 1 complete, update 1, delete 1, view final list)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Extends US1 but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Extends US1 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Extends US1 but independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Extends US1/US2 but independently testable

### Within Each User Story

- Models and store methods before service methods
- Service methods before CLI handlers
- Core implementation before error handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003, T004, T005)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All Polish tasks marked [P] can run in parallel (T045, T046)

---

## Parallel Example: User Story 1

```bash
# After Foundational phase is complete, these can be worked on in parallel:
# Developer A: Service layer
Task: "Implement TodoService.add_todo(title) method" (T014)
Task: "Implement TodoService.list_todos() method" (T015)

# Developer B: CLI layer (can start after service interface is defined)
Task: "Implement CLI.display_menu()" (T017)
Task: "Implement CLI.format_todo_list() helper" (T020)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add and View)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Demo/validate before proceeding

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Add User Story 5 → Test independently → Demo
7. Each story adds value without breaking previous stories

### Sequential Implementation (Recommended for Solo Developer)

1. Complete phases in order: Setup → Foundational → US1 → US2 → US3 → US4 → US5 → Polish
2. Validate each user story independently before moving to next
3. Commit after each completed user story phase

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (T013-T024)
   - Developer B: User Story 2 (T025-T030) - can start service layer
   - Developer C: User Story 3 (T031-T034) - can start service layer
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each user story phase or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All tasks include specific file paths for clarity
- No test tasks included (not requested in specification)

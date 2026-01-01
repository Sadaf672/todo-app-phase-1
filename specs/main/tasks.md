---

description: "Task list for the Todo App CLI Interface feature"
---

# Tasks: Command-Line Interface

**Input**: Design documents from `/specs/main/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: No tests requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/todo_app/
- [x] T002 Initialize Python 3.13+ project with proper dependencies
- [x] T003 [P] Configure linting and formatting tools (black, flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Setup UV virtual environment and dependencies
- [x] T005 [P] Configure black formatting and linter tools
- [x] T006 [P] Setup project structure (src/todo_app/, specs/history/, etc.)
- [x] T007 Create Task dataclass model with id, title, description, completed fields in src/todo_app/models.py
- [x] T008 Configure JSON persistence mechanism in TaskRepository class in src/todo_app/models.py
- [x] T009 Setup basic CLI framework and menu structure in src/todo_app/cli.py
- [x] T010 Configure type checking with mypy

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks to their todo list through an interactive menu

**Independent Test**: The application should present a main menu, allow me to select "Add Task", enter a title and description, and see the task added with a unique ID.

### Implementation for User Story 1

- [x] T011 [P] [US1] Create TaskRepository.add_task method in src/todo_app/models.py
- [x] T012 [P] [US1] Implement add_task functionality in src/todo_app/models.py (depends on T007)
- [x] T013 [US1] Implement add_task CLI command in src/todo_app/cli.py (depends on T012)
- [x] T014 [US1] Implement input validation for title in src/todo_app/cli.py
- [x] T015 [US1] Add error handling for empty titles in src/todo_app/cli.py
- [x] T016 [US1] Update main.py to integrate add_task functionality in src/todo_app/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to view all their tasks in a formatted table

**Independent Test**: The application should allow me to select "View Tasks" from the main menu and see a formatted table of all tasks with ID, status indicators, titles, and truncated descriptions.

### Implementation for User Story 2

- [x] T017 [P] [US2] Create TaskRepository.get_all_tasks method in src/todo_app/models.py
- [x] T018 [P] [US2] Implement view_tasks functionality in src/todo_app/models.py (depends on T017)
- [x] T019 [US2] Implement view_tasks CLI command with table formatting in src/todo_app/cli.py
- [x] T020 [US2] Implement status indicators [x]/[ ] in src/todo_app/cli.py
- [x] T021 [US2] Implement description truncation in src/todo_app/cli.py
- [x] T022 [US2] Add "No tasks" message when list is empty in src/todo_app/cli.py
- [x] T023 [US2] Update main.py to integrate view_tasks functionality in src/todo_app/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 4 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Allow users to mark tasks as complete so that they can track their progress

**Independent Test**: The application should allow me to select "Mark Task as Complete" from the menu, enter a valid task ID, and see the task status updated.

### Implementation for User Story 4

- [x] T024 [P] [US4] Create TaskRepository.mark_task_complete method in src/todo_app/models.py
- [x] T025 [P] [US4] Create TaskRepository.mark_task_incomplete method in src/todo_app/models.py
- [x] T026 [US4] Implement mark_task_complete CLI command in src/todo_app/cli.py
- [x] T027 [US4] Implement mark_task_incomplete CLI command in src/todo_app/cli.py
- [x] T028 [US4] Add error handling for invalid task IDs in src/todo_app/cli.py
- [x] T029 [US4] Update main.py to integrate mark_task functionality in src/todo_app/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 4 should all work independently

---

## Phase 6: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Allow users to update the title or description of a task so that they can keep their tasks current

**Independent Test**: The application should allow me to select "Update Task" from the menu, enter a valid task ID, and update the title and/or description.

### Implementation for User Story 3

- [x] T030 [P] [US3] Create TaskRepository.update_task method in src/todo_app/models.py
- [x] T031 [P] [US3] Implement update_task functionality in src/todo_app/models.py (depends on T030)
- [x] T032 [US3] Implement update_task CLI command in src/todo_app/cli.py
- [x] T033 [US3] Add error handling for invalid task IDs in src/todo_app/cli.py
- [x] T034 [US3] Update main.py to integrate update_task functionality in src/todo_app/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Allow users to delete tasks they no longer need so that they can keep their list clean

**Independent Test**: The application should allow me to select "Delete Task" from the menu, enter a valid task ID, and see the task removed with a confirmation message.

### Implementation for User Story 5

- [x] T035 [P] [US5] Create TaskRepository.delete_task method in src/todo_app/models.py
- [x] T036 [P] [US5] Implement delete_task functionality in src/todo_app/models.py (depends on T035)
- [x] T037 [US5] Implement delete_task CLI command in src/todo_app/cli.py
- [x] T038 [US5] Add error handling for invalid task IDs in src/todo_app/cli.py
- [x] T039 [US5] Update main.py to integrate delete_task functionality in src/todo_app/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T040 [P] Documentation updates in README.md
- [x] T041 Code cleanup and refactoring following clean code principles
- [x] T042 [P] Run type checker (mypy) and ensure 100% type annotation compliance
- [x] T043 [P] Run linter (flake8/black) and ensure PEP8 compliance
- [x] T044 Security hardening
- [x] T045 Run quickstart.md validation
- [x] T046 Verify all constitution principles adherence
- [x] T047 Update pyproject.toml with script entry point: [project.scripts] todo = "todo_app.main:main"

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/2/4 but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/2/3/4 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Create TaskRepository.add_task method in src/todo_app/models.py"
Task: "Implement add_task functionality in src/todo_app/models.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 4 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 4
   - Developer D: User Story 3
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
---

description: "Task list template for feature implementation"
---

# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!-- 
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.
  
  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/
  
  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  
  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize [language] project with [framework] dependencies
- [ ] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Setup UV virtual environment and dependencies
- [ ] T005 [P] Configure black formatting and linter tools
- [ ] T006 [P] Setup project structure (src/todo_app/, specs/history/, etc.)
- [ ] T007 Create Task dataclass model with id, title, description, completed, priority, tags fields
- [ ] T008 Configure in-memory storage mechanism (global list or repository class)
- [ ] T009 Setup CLI framework (click or argparse) and basic command structure
- [ ] T010 Configure type checking with mypy

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for [endpoint] in tests/contract/test_[name].py
- [ ] T011 [P] [US1] Integration test for [user journey] in tests/integration/test_[name].py

### Implementation for User Story 1

- [ ] T012 [P] [US1] Create TaskRepository class for in-memory storage in src/todo_app/repository.py
- [ ] T013 [P] [US1] Implement add_task functionality in src/todo_app/main.py
- [ ] T014 [US1] Implement view_tasks functionality in src/todo_app/main.py (depends on T012)
- [ ] T015 [US1] Implement CLI command for adding tasks using click/argparse in src/todo_app/cli.py
- [ ] T016 [US1] Implement CLI command for viewing tasks using click/argparse in src/todo_app/cli.py
- [ ] T017 [US1] Add type hints to all functions and methods

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - [Title] (Priority: P2)

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T018 [P] [US2] Contract test for [endpoint] in tests/contract/test_[name].py
- [ ] T019 [P] [US2] Integration test for [user journey] in tests/integration/test_[name].py

### Implementation for User Story 2

- [ ] T020 [P] [US2] Implement update_task functionality in src/todo_app/main.py
- [ ] T021 [P] [US2] Implement delete_task functionality in src/todo_app/main.py
- [ ] T022 [US2] Implement CLI command for updating tasks using click/argparse in src/todo_app/cli.py
- [ ] T023 [US2] Implement CLI command for deleting tasks using click/argparse in src/todo_app/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - [Title] (Priority: P3)

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US3] Contract test for [endpoint] in tests/contract/test_[name].py
- [ ] T025 [P] [US3] Integration test for [user journey] in tests/integration/test_[name].py

### Implementation for User Story 3

- [ ] T026 [P] [US3] Implement mark_task_completed functionality in src/todo_app/main.py
- [ ] T027 [P] [US3] Implement CLI command for marking tasks as complete/incomplete using click/argparse in src/todo_app/cli.py
- [ ] T028 [US3] Add error handling for invalid task IDs in all operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Priority and Tag Management (Priority: P2)

**Goal**: Enable users to assign priority levels (High, Medium, Low) and multiple tags to tasks, with search, filter, and sort capabilities

**Independent Test**: Users can add tasks with priority and tags, search tasks by keyword in title/description/tags, filter tasks by status/priority/tag, and sort tasks by priority/title/status

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T029 [P] [US4] Contract test for priority/tag functionality in tests/contract/test_[name].py
- [ ] T030 [P] [US4] Integration test for priority/tag workflow in tests/integration/test_[name].py

### Implementation for User Story 4

- [ ] T031 [P] [US4] Extend Task model with priority and tags fields in src/todo_app/models.py
- [ ] T032 [US4] Update TaskRepository to handle priority and tags in src/todo_app/repository.py
- [ ] T033 [P] [US4] Implement search functionality by keyword in title/description/tags in src/todo_app/main.py
- [ ] T034 [P] [US4] Implement filter functionality by status/priority/tag in src/todo_app/main.py
- [ ] T035 [US4] Implement sort functionality by priority/title/status in src/todo_app/main.py
- [ ] T036 [US4] Add CLI command for setting task priority in src/todo_app/cli.py
- [ ] T037 [US4] Add CLI command for adding/removing tags in src/todo_app/cli.py
- [ ] T038 [US4] Add CLI command for searching tasks in src/todo_app/cli.py
- [ ] T039 [US4] Add CLI command for filtering tasks in src/todo_app/cli.py
- [ ] T040 [US4] Add CLI command for sorting tasks in src/todo_app/cli.py
- [ ] T041 [US4] Update output formatting to show priority and tags in list/view in src/todo_app/cli.py
- [ ] T042 [US4] Implement validation for priority values and prevent duplicate tags in src/todo_app/main.py
- [ ] T043 [US4] Ensure case-insensitive tags and priority sorting (High > Medium > Low) in src/todo_app/main.py
- [ ] T044 [US4] Maintain backward compatibility for existing tasks without priority/tags in src/todo_app/main.py

**Checkpoint**: At this point, User Story 4 should be fully functional with priority, tag, search, filter, and sort capabilities

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] TXXX [P] Documentation updates in docs/
- [ ] TXXX Code cleanup and refactoring following clean code principles
- [ ] TXXX [P] Run type checker (mypy) and ensure 100% type annotation compliance
- [ ] TXXX [P] Run linter (flake8/black) and ensure PEP8 compliance
- [ ] TXXX Security hardening
- [ ] TXXX Run quickstart.md validation
- [ ] TXXX Verify all constitution principles adherence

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
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for [endpoint] in tests/contract/test_[name].py"
Task: "Integration test for [user journey] in tests/integration/test_[name].py"

# Launch all models for User Story 1 together:
Task: "Create [Entity1] model in src/models/[entity1].py"
Task: "Create [Entity2] model in src/models/[entity2].py"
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
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Constitution Compliance

Throughout all phases:
- Ensure Python 3.13+ compatibility
- Use UV for all package management
- Follow clean code principles
- Maintain 100% type annotation
- Follow PEP8 with black formatting
- Follow spec-driven development (spec → plan → implementation)
- Design with testability in mind

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

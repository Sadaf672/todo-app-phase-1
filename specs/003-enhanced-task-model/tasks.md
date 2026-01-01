---

description: "Task list template for feature implementation"
---

# Tasks: Enhanced Task Model with Priority and Tags

**Input**: Design documents from `/specs/003-enhanced-task-model/`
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
- [ ] T002 Initialize Python 3.13+ project with UV dependencies
- [ ] T003 [P] Configure black formatting and linter tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Setup UV virtual environment and dependencies
- [ ] T005 [P] Configure black formatting and linter tools
- [ ] T006 [P] Setup project structure (src/todo_app/, specs/history/, etc.)
- [x] T007 Create Task dataclass model with id, title, description, completed, priority, tags fields
- [ ] T008 Configure in-memory storage mechanism (global list or repository class)
- [ ] T009 Setup CLI framework (click or argparse) and basic command structure
- [ ] T010 Configure type checking with mypy

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Enhanced Task Organization (Priority: P1) 🎯 MVP

**Goal**: Enable users to assign priority levels (High, Medium, Low) to their tasks for better organization and focus on important tasks first.

**Independent Test**: Can be fully tested by creating tasks with different priority levels and verifying they are stored and displayed correctly, delivering immediate value in task prioritization.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T011 [P] [US1] Contract test for priority functionality in tests/contract/test_priority.py
- [ ] T012 [P] [US1] Integration test for priority workflow in tests/integration/test_priority.py

### Implementation for User Story 1

- [x] T013 [P] [US1] Create Priority enum in src/todo_app/models.py
- [x] T014 [US1] Update Task dataclass to include priority field in src/todo_app/models.py
- [x] T015 [US1] Set default priority to Priority.MEDIUM in src/todo_app/models.py
- [x] T016 [US1] Add type hints and docstrings for priority field in src/todo_app/models.py
- [x] T017 [US1] Update repository methods to handle priority field in src/todo_app/repository.py
- [x] T018 [US1] Add validation for priority values in src/todo_app/models.py
- [ ] T019 [US1] Add tests for priority functionality in tests/unit/test_task.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Categorization with Tags (Priority: P2)

**Goal**: Enable users to assign multiple tags/labels to their tasks (e.g., work, home, personal) to categorize and group related tasks together.

**Independent Test**: Can be fully tested by creating tasks with multiple tags and verifying they are stored and displayed correctly, delivering value in task categorization.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US2] Contract test for tags functionality in tests/contract/test_tags.py
- [ ] T021 [P] [US2] Integration test for tags workflow in tests/integration/test_tags.py

### Implementation for User Story 2

- [x] T022 [P] [US2] Update Task dataclass to include tags field in src/todo_app/models.py
- [x] T023 [US2] Set default tags to empty list using field(default_factory=list) in src/todo_app/models.py
- [x] T024 [US2] Add type hints and docstrings for tags field in src/todo_app/models.py
- [x] T025 [US2] Update repository methods to handle tags field in src/todo_app/repository.py
- [x] T026 [US2] Implement tag normalization (lowercase storage) in src/todo_app/models.py
- [x] T027 [US2] Add validation to prevent duplicate tags (case-insensitive) in src/todo_app/models.py
- [x] T028 [US2] Add validation to strip whitespace and reject empty tags in src/todo_app/models.py
- [ ] T029 [US2] Add tests for tags functionality in tests/unit/test_task.py

**Checkpoint**: At this point, User Story 2 should be fully functional and testable independently

---

## Phase 5: User Story 3 - Backward Compatibility (Priority: P3)

**Goal**: Ensure all existing tasks and functionality continue working after the model update so that users don't lose any data or break their existing workflow.

**Independent Test**: Can be fully tested by running all existing functionality with the updated model and verifying no errors occur, delivering value in maintaining existing functionality.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US3] Contract test for backward compatibility in tests/contract/test_backward_compatibility.py
- [ ] T031 [P] [US3] Integration test for backward compatibility workflow in tests/integration/test_backward_compatibility.py

### Implementation for User Story 3

- [x] T032 [P] [US3] Verify existing tasks get default priority (Medium) when loaded in src/todo_app/models.py
- [x] T033 [US3] Verify existing tasks get empty tags list when loaded in src/todo_app/models.py
- [x] T034 [US3] Test all existing operations (add, update, delete, complete) with new model in src/todo_app/main.py
- [x] T035 [US3] Ensure old and new tasks coexist without issues in src/todo_app/repository.py
- [ ] T036 [US3] Add backward compatibility tests in tests/unit/test_backward_compatibility.py
- [x] T037 [US3] Run all existing functionality with updated model to verify no errors occur

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Priority and Tag Management (Priority: P2)

**Goal**: Enable users to assign priority levels (High, Medium, Low) and multiple tags to tasks, with search, filter, and sort capabilities

**Independent Test**: Users can add tasks with priority and tags, search tasks by keyword in title/description/tags, filter tasks by status/priority/tag, and sort tasks by priority/title/status

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US4] Contract test for priority/tag functionality in tests/contract/test_priority_tag.py
- [ ] T039 [P] [US4] Integration test for priority/tag workflow in tests/integration/test_priority_tag.py

### Implementation for User Story 4

- [x] T040 [P] [US4] Extend Task model with priority and tags fields in src/todo_app/models.py
- [x] T041 [US4] Update TaskRepository to handle priority and tags in src/todo_app/repository.py
- [x] T042 [P] [US4] Implement search functionality by keyword in title/description/tags in src/todo_app/main.py
- [x] T043 [P] [US4] Implement filter functionality by status/priority/tag in src/todo_app/main.py
- [x] T044 [US4] Implement sort functionality by priority/title/status in src/todo_app/main.py
- [x] T045 [US4] Add CLI command for setting task priority in src/todo_app/cli.py
- [x] T046 [US4] Add CLI command for adding/removing tags in src/todo_app/cli.py
- [x] T047 [US4] Add CLI command for searching tasks in src/todo_app/cli.py
- [x] T048 [US4] Add CLI command for filtering tasks in src/todo_app/cli.py
- [x] T049 [US4] Add CLI command for sorting tasks in src/todo_app/cli.py
- [x] T050 [US4] Update output formatting to show priority and tags in list/view in src/todo_app/cli.py
- [x] T051 [US4] Implement validation for priority values and prevent duplicate tags in src/todo_app/main.py
- [x] T052 [US4] Ensure case-insensitive tags and priority sorting (High > Medium > Low) in src/todo_app/main.py
- [x] T053 [US4] Maintain backward compatibility for existing tasks without priority/tags in src/todo_app/main.py

**Checkpoint**: At this point, User Story 4 should be fully functional with priority, tag, search, filter, and sort capabilities

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T054 [P] Documentation updates in docs/
- [ ] T055 Code cleanup and refactoring following clean code principles
- [ ] T056 [P] Run type checker (mypy) and ensure 100% type annotation compliance
- [ ] T057 [P] Run linter (flake8/black) and ensure PEP8 compliance
- [ ] T058 Security hardening
- [ ] T059 Run quickstart.md validation
- [ ] T060 Verify all constitution principles adherence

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
Task: "Contract test for priority functionality in tests/contract/test_priority.py"
Task: "Integration test for priority workflow in tests/integration/test_priority.py"

# Launch all models for User Story 1 together:
Task: "Create Priority enum in src/todo_app/models.py"
Task: "Update Task dataclass to include priority field in src/todo_app/models.py"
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
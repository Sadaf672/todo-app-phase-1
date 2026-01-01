# Implementation Tasks: Intelligent Features - Recurring Tasks and Time-based Notifications

**Feature**: Intelligent Features - Recurring Tasks and Time-based Notifications
**Branch**: `004-intelligent-features`
**Created**: 2026-01-01
**Status**: Ready for Implementation

## Implementation Strategy

This implementation follows a phased approach with user stories as the primary organization unit. Each user story will be implemented as a complete, independently testable increment. The approach prioritizes delivering core functionality first (MVP) before adding advanced features.

**MVP Scope**: User Story 1 (Recurring Tasks) - Basic recurring task functionality with daily, weekly, and monthly frequencies.

**Phases**:
1. Setup: Project structure and foundational components
2. Foundational: Core data model and service infrastructure
3. User Story 1: Recurring Tasks (P1 priority)
4. User Story 2: Time-based Notifications (P1 priority)
5. User Story 3: Due Date UI Integration (P2 priority)
6. Polish: Cross-cutting concerns and integration testing

## Dependencies

- User Story 1 (Recurring Tasks) must be completed before User Story 2 (Notifications) can be fully tested
- Foundational tasks must be completed before any user story implementation
- Data model updates are required before service implementations

## Parallel Execution Opportunities

- UI components can be developed in parallel with service implementations
- Notification service can be developed in parallel with recurring task service
- CLI command updates can be developed in parallel with service implementations

---

## Phase 1: Setup

- [X] T001 Create required directory structure in src/todo_app/services/
- [X] T002 Create required directory structure in src/todo_app/ui/
- [X] T003 Create __init__.py files in all new directories
- [ ] T004 Update pyproject.toml with any new dependencies if needed

## Phase 2: Foundational

- [X] T005 [P] Update Task model in src/todo_app/models.py with new fields (isRecurring, frequency, dueDate, baseDate)
- [X] T006 [P] Update Task model validation rules to handle new fields
- [X] T007 [P] Update Task model __post_init__ method to handle new fields
- [X] T008 [P] Update Task model to handle backward compatibility for existing tasks
- [X] T009 [P] Create recurring_service.py in src/todo_app/services/
- [X] T010 [P] Create notification_service.py in src/todo_app/services/
- [X] T011 [P] Create utility functions for date/time calculations in src/todo_app/lib/datetime_utils.py
- [X] T012 [P] Update task_service.py to handle recurring task logic when completing tasks

## Phase 3: User Story 1 - Create Recurring Tasks (Priority: P1)

- [X] T013 [US1] Implement recurring task creation logic in recurring_service.py
- [X] T014 [US1] Implement next due date calculation for daily frequency
- [X] T015 [US1] Implement next due date calculation for weekly frequency
- [X] T016 [US1] Implement next due date calculation for monthly frequency
- [X] T017 [US1] Implement month-end edge case handling for recurring tasks
- [X] T018 [US1] Update CLI commands to accept recurring task parameters
- [X] T019 [US1] Add recurring task options to task creation in CLI
- [X] T020 [US1] Implement recurring task completion logic that creates new instances
- [X] T021 [US1] Test recurring task creation with different frequencies
- [X] T022 [US1] Test recurring task completion creates new instances correctly
- [X] T023 [US1] Test month-end edge cases for recurring tasks

## Phase 4: User Story 2 - Receive Time-based Notifications (Priority: P1)

- [X] T024 [US2] Implement notification permission request functionality
- [X] T025 [US2] Create background notification checking thread in notification_service.py
- [X] T026 [US2] Implement notification check interval (every 60 seconds)
- [X] T027 [US2] Implement logic to find tasks where dueDate <= CurrentTime
- [X] T028 [US2] Implement browser notification triggering with task title
- [X] T029 [US2] Implement "Complete Now" action button in notifications
- [X] T030 [US2] Implement overdue task visual indicators (red border/badge)
- [X] T031 [US2] Add notification settings API endpoints
- [X] T032 [US2] Test notification system with various due dates
- [X] T033 [US2] Test overdue task visual indicators
- [X] T034 [US2] Test notification permission handling

## Phase 5: User Story 3 - Set Due Dates with Time Picker (Priority: P2)

- [X] T035 [US3] Implement date-time picker for task creation in UI
- [X] T036 [US3] Update CLI to accept due date parameters in ISO 8601 format
- [X] T037 [US3] Implement date-time validation in task creation
- [X] T038 [US3] Add due date display in task listing
- [X] T039 [US3] Implement date-time parsing from user input
- [X] T040 [US3] Test date-time picker functionality
- [X] T041 [US3] Test due date persistence and retrieval

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T042 Update documentation with new features
- [X] T043 Add error handling for notification permission denials
- [X] T044 Add performance monitoring for notification checking process
- [X] T045 Ensure notification checking process uses <5% CPU resources
- [X] T046 Add tests for all new functionality
- [X] T047 Integration test recurring tasks with notifications
- [X] T048 Update README with new feature documentation
- [X] T049 Run full test suite to ensure backward compatibility
- [X] T050 Code review and cleanup
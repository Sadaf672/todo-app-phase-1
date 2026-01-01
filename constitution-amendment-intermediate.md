# Constitution Amendment: Intermediate Level Features

## Purpose
Briefly explain that this amendment extends the original constitution to support organization and usability improvements without breaking existing functionality.

## Effective From
Spec 003 onwards

## New Non-Negotiable Rules (Additions Only)
Numbered list of new rules that must be followed:

1. Task model must be extended with:
   - priority: enum (High, Medium, Low, default Medium)
   - tags: list[str] (empty by default)
2. All existing repository methods must continue to work with the updated Task model.
3. New repository methods may be added only through proper specifications.
4. CLI must support:
   - Setting priority when adding/updating tasks
   - Adding/removing tags
   - Search command with keyword matching in title/description/tags
   - Filter options in list command (by status, priority, tag)
   - Sort options in list command (by priority, title alphabetically, status)
5. Priority order for sorting: High > Medium > Low
6. Tags are case-insensitive and stored in lowercase internally.
7. Output formatting must clearly show priority and tags in list/view:
   - e.g., [ ] (High) Buy groceries [home, shopping]
8. Use standard library only — no external dependencies (e.g., no rich, no click yet).
9. Backward compatibility: Existing tasks (without priority/tags) must display cleanly (show default Medium, empty tags).
10. All new code must follow existing clean code standards: type hints, docstrings, single responsibility, PEP8.
11. Validation: Reject invalid priorities; prevent duplicate tags.
12. Search is case-insensitive and partial match.
13. Multiple filters can be combined (e.g., show completed high-priority work tasks).

## Modified Rules (if any)
- List any changes to previous rules (likely none, but mention if needed).

## Constraints
- Still in-memory only (no persistence)
- CLI remains argparse-based
- No due dates yet (that's Advanced Level)

## Acceptance
This amendment is active immediately for all new specifications starting from Spec 003.

End with: "All previous constitution rules remain in force unless explicitly modified here."
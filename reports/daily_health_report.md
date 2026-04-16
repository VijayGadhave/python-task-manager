# Daily Code Health Report

Date: 2026-04-16

## Issues Found

- Functions missing docstrings: `summarise_tasks` (tasks.py:91)
- Functions missing type hints: `summarise_tasks` (tasks.py:91)
- TODO/FIXME comments: 2 found
  - `tasks.py:89` — `# TODO: add a sort_tasks function that sorts by priority (high first)`
  - `tasks.py:90` — `# TODO: add a due_date field to tasks in a future version`

## Test Coverage

- Total tests: 12

## Status

NEEDS ATTENTION

## Actions Taken

- Added docstring to `summarise_tasks` in `tasks.py`
- Added type hints (`tasks: list[dict]) -> dict`) to `summarise_tasks` in `tasks.py`
- Changes committed with message: `chore: automated health fix — 2026-04-16`

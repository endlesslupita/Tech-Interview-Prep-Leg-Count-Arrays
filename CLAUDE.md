# Tech Interview Prep: Animal Leg Count in the Forest

AD311 Intermediate Application Development 1 — Array practice assignment.

## Problem Summary
Given an array `animals` of animal name strings, return the count of animals with exactly four legs.

Known leg counts:
- Four legs: `lion`, `deer`, `elephant`, `horse`, `dog`, `cat`
- Two legs: `monkey`, `parrot`, `ostrich`
- No legs: `snake`, `worm`
- More than four legs: `spider`, `ant`, `centipede`

Example: `['lion', 'monkey', 'deer', 'snake', 'elephant']` → `3`

## Workflow
- Generate a naive solution first, then optimize and explain trade-offs.
- Analyze time and space complexity for each approach.
- Create pytest unit tests: 3+ normal cases and 3+ edge cases.
- Create ASCII diagrams illustrating array traversal for whiteboarding.
- Verbally explain decisions as if in a live coding interview.

## Style
- Use Pythonic idioms (list comprehensions, built-ins like `sum`, etc.).
- Include docstrings with complexity analysis on every function.
- Test files should be named `test_<solution_file>.py`.

## Deliverables (per assignment)
- Solution file with naive and optimized implementations
- Pytest test file (3+ normal, 3+ edge cases)
- ASCII diagram(s) of the approach
- Complexity analysis in docstrings

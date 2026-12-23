# Student Grade Management System

A console program in a single C file for registering students, recording course grades, and computing a credit-weighted GPA.

Author: GADZIDE Komi Joël — November 2024

## Features

- Student registration (name, program, auto-assigned ID)
- Grade entry per student: course code, course name, credits (1-10), grade (0-100)
- GPA calculation for every student, weighted by credits
- List of all students with GPA and number of courses
- Per-student detail view with the full course transcript
- Input validation: unknown IDs, out-of-range credits or grades, non-numeric input

Data is kept in memory only — there is no file storage, so records disappear when the program exits.

## Concepts Demonstrated

- Structure arrays for data management
- Menu-driven user interface
- Input validation and error handling
- Weighted averages and grade conversions

## Compilation and Execution

```sh
gcc -o grade_manager main.c
```

```sh
./grade_manager      # Linux / macOS
grade_manager.exe    # Windows
```

## Grade to GPA conversion

| Percentage | Grade point |
|------------|-------------|
| >= 90      | 4.0         |
| >= 80      | 3.0         |
| >= 70      | 2.0         |
| >= 60      | 1.0         |
| < 60       | 0.0         |

GPA = sum(grade point × credits) / sum(credits).

## Suggested Tests

1. Add several students with different programs, then list them.
2. Enter courses with different credit values and verify the GPA by hand:

   - Programming (4 credits, 85%) → 3.0
   - Mathematics (3 credits, 92%) → 4.0
   - Physics (3 credits, 78%) → 2.0

   Expected GPA ≈ 3.0 (12 + 12 + 6 = 30 points over 10 credits).

3. Edge cases: a student with no courses (GPA 0.00), a grade of 0, a grade of 100, credits typed as 0 or 11 (must be rejected), and a non-numeric menu choice (must return to the menu).

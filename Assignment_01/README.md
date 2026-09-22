# Assignment 1 — Student Support Rule Engine

## Program Description

This program collects a student's attendance percentage, assignment average, and number of missed submissions. It validates the input values, classifies the student into a support-priority category, and displays an appropriate advisory message.

## Support-Priority Rules

### High Priority

A student is classified as High priority when:

- Attendance is below 60, OR
- Missed submissions are 4 or more.

### Moderate Priority

A student is classified as Moderate priority when:

- Attendance is below 75, OR
- Assignment average is below 60, OR
- Missed submissions are 2 or more.

### Routine Monitoring

A student is classified as Routine monitoring when none of the High priority or Moderate priority conditions are true.

## Files

### support_engine.py

Contains the input validation functions, support classification function, advisory message function, and main program.

### test_support_engine.py

Contains assert statements that test the classification rules and advisory messages.

### README.md

Contains the assignment description, rules, file descriptions, commands, and limitations.

## Run the Program

From the repository root:

```text
uv run python Assignment_01/support_engine.py
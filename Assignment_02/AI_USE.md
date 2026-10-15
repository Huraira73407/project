# AI Use Record

## Tools used
ChatGPT was used to help draft and review the structure of the Python class, demonstration, tests, and documentation. The student must read, run, and understand the submitted code and should update this record to accurately reflect their own use.

## Prompts and response summaries
1. Prompt: “Read and understand Assignment 2 and provide code for every section.” Summary: produced a class design with loading, schema validation, auditing, cleaning, median imputation, and JSON export.
2. Prompt: “Include tests and documentation for the assignment requirements.” Summary: drafted assertion-based tests, a demonstration script, and README explanations.

## Review / correction
The code should be verified against the complete instructor-provided CSV before submission. The assignment's expected counts are used as test expectations, but they are not proof that tests pass until the supplied file is in place and the tests run successfully. Check that personal-case predictions match actual output and document any correction honestly.

## Verification
Run:
```bash
uv run python Assignment_02/demo.py
uv run python Assignment_02/test_patient_dataset.py
```
Inspect `output/audit.json` by loading it with `json.load()`, check the cleaned CSV, and be prepared to explain the copy, duplicate handling, numeric coercion, valid-only median, and imputation flags. Replace this section with the actual commands run and results before submission.

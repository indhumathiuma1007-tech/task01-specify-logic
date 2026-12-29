# Task 01: Specify Logic

## Objective
Write the truth table and clock/reset assumptions for a simulated digital controller.

## Logic
Y = (NOT reset) AND enable AND input_a AND input_b

| reset | enable | input_a | input_b | Y |
|---|---|---|---|---|
| 1 | X | X | X | 0 |
| 0 | 0 | X | X | 0 |
| 0 | 1 | 0 | X | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |

X = 0 or 1. All 16 rows are in truth-table.csv.

## Clock and reset assumptions
The data has no clock, so these are design choices.
- Reset is active-high and has priority.
- In a clocked version, output updates on the rising edge and reset is synchronous.
- enable = 0 gives output 0 (no hold).
- Missing or non-binary inputs are rejected.

## Files
- practice-data.csv: synthetic input, unchanged
- check.py: program
- truth-table.csv: output
- validation-results.csv: test results
- run-log.png: evidence

## Workflow
practice-data.csv -> check.py -> truth-table.csv and validation-results.csv

## How to run
python check.py  (Python 3, GitHub Codespaces)

## Validation
16/16 practice cases matched. Normal, missing-input and invalid-input tests passed.

## Limitations
Synthetic data. Checks logic only, not clock timing or hardware.
# Challenger Model Selection Report

## Purpose

Compares vanilla historical VaR, residual-corrected VaR, and conservative tail-envelope variants using exception rate, false-safe rate, overreach proxy, and complexity penalty.

## Validation ranking and test results

The review score uses validation only. The last column reports subsequent test performance.

| candidate                  |   exception_rate |   false_safe_rate |   coverage_overreach_proxy |   complexity_penalty |   target_exception_rate |   exception_excess |   exception_shortfall |   review_score | selected   | selection_rationale                | selection_split   |   validation_days |   test_days |   test_exception_rate |
|:---------------------------|-----------------:|------------------:|---------------------------:|---------------------:|------------------------:|-------------------:|----------------------:|---------------:|:-----------|:-----------------------------------|:------------------|------------------:|------------:|----------------------:|
| vanilla_historical_var     |       0.00769231 |        0.00769231 |                        0   |                0     |                    0.01 |                  0 |            0.00230769 |     0.00311538 | True       | selected champion for review       | validation        |               130 |         130 |                     0 |
| conservative_tail_envelope |       0.00769231 |        0.00769231 |                        0   |                0.02  |                    0.01 |                  0 |            0.00230769 |     0.0231154  | False      | retained as challenger / benchmark | validation        |               130 |         130 |                     0 |
| residual_corrected_var     |       0          |        0          |                        0.4 |                0.004 |                    0.01 |                  0 |            0.01       |     0.1075     | False      | retained as challenger / benchmark | validation        |               130 |         130 |                     0 |

## Use

This converts model development from a single chosen model into an explicit champion/challenger decision record.

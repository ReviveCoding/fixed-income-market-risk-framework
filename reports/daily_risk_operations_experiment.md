# Daily Risk Operations Experiment

## Status

PASS

## Objective

Simulate a daily market-risk operating workflow using generated VaR, residual-corrected VaR, trained overlay VaR, stress-gate VaR, and conservative envelope policies.

## Selected policy

**vanilla_var**

## Validation ranking

The simulation compares absolute next-day moves to limits. Calibration uses training outcomes. The policy and ridge penalty are frozen after validation. Exact ties favor vanilla VaR. One boundary origin is purged at each split. Actions are logged after the target date loss is observed.

| policy                   |   observations |   exception_rate |   exception_count |   mean_utilization |   p95_utilization |   false_safe_days |   avg_overconservatism |   review_burden_amber_red |   red_days |   amber_days |   review_efficiency_score |
|:-------------------------|---------------:|-----------------:|------------------:|-------------------:|------------------:|------------------:|-----------------------:|--------------------------:|-----------:|-------------:|--------------------------:|
| vanilla_var              |            128 |                0 |                 0 |           0.149698 |          0.387956 |                 0 |              0         |                         0 |          0 |            0 |                 0         |
| residual_corrected_var   |            128 |                0 |                 0 |           0.106927 |          0.277112 |                 0 |              0.4       |                         0 |          0 |            0 |                 0.4       |
| trained_overlay_var      |            128 |                0 |                 0 |           0.145699 |          0.380256 |                 0 |              0.0283335 |                         0 |          0 |            0 |                 0.0283335 |
| stress_gate_var          |            128 |                0 |                 0 |           0.149698 |          0.387956 |                 0 |              0         |                         0 |          0 |            0 |                 0         |
| conservative_envelope    |            128 |                0 |                 0 |           0.106927 |          0.277112 |                 0 |              0.4       |                         0 |          0 |            0 |                 0.4       |
| hybrid_operations_policy |            128 |                0 |                 0 |           0.145699 |          0.380256 |                 0 |              0.0283335 |                         0 |          0 |            0 |                 0.0283335 |

## Test comparison

| policy                   |   observations |   exception_rate |   exception_count |   mean_utilization |   p95_utilization |   false_safe_days |   avg_overconservatism |   review_burden_amber_red |   red_days |   amber_days |   review_efficiency_score | selected_on_validation   | split   |
|:-------------------------|---------------:|-----------------:|------------------:|-------------------:|------------------:|------------------:|-----------------------:|--------------------------:|-----------:|-------------:|--------------------------:|:-------------------------|:--------|
| vanilla_var              |            130 |                0 |                 0 |           0.191195 |          0.578125 |                 0 |              0         |                         0 |          0 |            0 |                 0         | True                     | test    |
| residual_corrected_var   |            130 |                0 |                 0 |           0.136568 |          0.412946 |                 0 |              0.4       |                         0 |          0 |            0 |                 0.4       | False                    | test    |
| trained_overlay_var      |            130 |                0 |                 0 |           0.185428 |          0.56322  |                 0 |              0.0326718 |                         0 |          0 |            0 |                 0.0326718 | False                    | test    |
| stress_gate_var          |            130 |                0 |                 0 |           0.18432  |          0.545563 |                 0 |              0.028567  |                         0 |          0 |            0 |                 0.028567  | False                    | test    |
| conservative_envelope    |            130 |                0 |                 0 |           0.136568 |          0.412946 |                 0 |              0.4       |                         0 |          0 |            0 |                 0.4       | False                    | test    |
| hybrid_operations_policy |            130 |                0 |                 0 |           0.185428 |          0.56322  |                 0 |              0.0326718 |                         0 |          0 |            0 |                 0.0326718 | False                    | test    |

## Action distribution

| risk_zone   |   days |
|:------------|-------:|
| GREEN       |    130 |

## Interpretation

The experiment translates model outputs into a desk-review style monitoring process: GREEN days require routine monitoring, AMBER days require review, and RED days require breach escalation and risk-reduction consideration. All actions are simulated and based on proxy P&L/risk outputs.

## Claim boundary

This is an offline operational simulation. It does not use proprietary JPMC data, real desk positions, official actual P&L, or official hypothetical P&L.

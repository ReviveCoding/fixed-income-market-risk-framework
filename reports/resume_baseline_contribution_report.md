# Resume Baseline Contribution Report

## Status

PASS

## Purpose

This report translates model-development and operations-simulation outputs into resume-safe baseline-vs-method contribution metrics.

## Selected operating method

**vanilla_var**

## Baseline-vs-method summary

| metric                          | baseline    |   baseline_value | method              |   method_value |   absolute_change | relative_reduction_pct   | unit   | note                                                             |
|:--------------------------------|:------------|-----------------:|:--------------------|---------------:|------------------:|:-------------------------|:-------|:-----------------------------------------------------------------|
| exception_rate                  | vanilla_var |         0        | vanilla_var         |       0        |                 0 | NA                       | rate   | Primary risk-control metric.                                     |
| false_safe_days                 | vanilla_var |         0        | vanilla_var         |       0        |                 0 | NA                       | days   | Days where realized next-day loss exceeded selected risk number. |
| red_days                        | vanilla_var |         0        | vanilla_var         |       0        |                 0 | NA                       | days   | Breach/escalation days in simulated operations.                  |
| amber_days                      | vanilla_var |         0        | vanilla_var         |       0        |                 0 | NA                       | days   | Review-zone days in simulated operations.                        |
| review_burden_amber_red         | vanilla_var |         0        | vanilla_var         |       0        |                 0 | NA                       | days   | Total RED+AMBER review burden.                                   |
| p95_limit_utilization           | vanilla_var |         0.578125 | vanilla_var         |       0.578125 |                 0 | 0.0                      | ratio  | Lower means lower tail utilization under selected risk number.   |
| trained_overlay_exception_rate  | vanilla_var |         0        | trained_var_overlay |       0        |                 0 | NA                       | rate   | Test period comparison after validation selection.               |
| trained_overlay_false_safe_days | vanilla_var |         0        | trained_var_overlay |       0        |                 0 | NA                       | days   | Challenger model comparison.                                     |

## Test period outcomes

Relative reductions are undefined for zero baselines. A tie provides no evidence of improvement.

- Exception rate: 0.00% → 0.00% (relative reduction NA)
- False-safe days: 0 → 0 (relative reduction NA)
- RED/AMBER review burden: 0 → 0 days (relative reduction NA)
- Average proportional uplift over baseline = 0.00

## Resume-ready bullets

1. Built and locally validated a fixed-income market-risk model development framework with public-compatible Treasury/OAS data, synthetic corporate-credit portfolios, mortgage proxy pools, VaR/ES, stressed VaR, rolling backtesting, P&L attribution proxy, FRTB-inspired diagnostics, reverse stress testing, and function/performance evaluation reports.

2. Compared six daily risk policies using chronological training, validation and test periods. The validation choice (vanilla_var) recorded 0 absolute-move breaches in 130 test days versus 0 for vanilla VaR.

## Claim boundary

These metrics are from an offline/local simulation using public-compatible market data artifacts, synthetic corporate-credit portfolios, mortgage proxy pools, and proxy P&L/risk outputs. They should not be described as production bank results, proprietary trading-desk results, regulatory capital certification, or official Freddie Mac model replication.

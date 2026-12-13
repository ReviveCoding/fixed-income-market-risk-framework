# Function and Performance Evaluation Report

## Overall status

**REVIEW**

## Purpose

This report summarizes functional correctness and model-performance evidence for the Fixed-Income Market Risk Model Development Framework.

## Evaluation scope

### Functional evaluation
- Local package import
- Pipeline execution
- Required artifact generation
- Mortgage input availability and pool types when supplied
- Test suite execution
- Required report/output availability

### Performance evaluation
- VaR / Expected Shortfall output generation
- Stressed VaR
- Rolling backtesting outputs
- Exception diagnostics
- P&L attribution proxy
- Challenger model selection
- FRTB-inspired diagnostics
- Reverse stress diagnostics
- Mortgage proxy quality checks
- Trained VaR overlay evaluation
- Daily risk operations policy comparison
- Limit-monitoring action simulation

## Summary table

| section                   | metric                                      | value                           | status   | note   |
|:--------------------------|:--------------------------------------------|:--------------------------------|:---------|:-------|
| functional_artifacts      | outputs/run_summary.json                    | True                            | PASS     |        |
| functional_artifacts      | outputs/var_es_by_portfolio.csv             | True                            | PASS     |        |
| functional_artifacts      | outputs/backtesting_exceptions.csv          | True                            | PASS     |        |
| functional_artifacts      | outputs/challenger_model_selection.csv      | True                            | PASS     |        |
| functional_artifacts      | outputs/pnl_attribution_summary.csv         | True                            | PASS     |        |
| functional_artifacts      | outputs/frtb_inspired_diagnostics.csv       | True                            | PASS     |        |
| functional_artifacts      | outputs/reverse_stress_diagnostics.csv      | True                            | PASS     |        |
| functional_artifacts      | reports/model_validation_memo.md            | True                            | PASS     |        |
| functional_artifacts      | reports/regulatory_mapping_memo.md          | True                            | PASS     |        |
| functional_artifacts      | outputs/trained_var_overlay_model.json      | True                            | PASS     |        |
| functional_artifacts      | outputs/trained_var_overlay_predictions.csv | True                            | PASS     |        |
| functional_artifacts      | outputs/trained_var_overlay_evaluation.csv  | True                            | PASS     |        |
| functional_artifacts      | outputs/daily_risk_operations_log.csv       | True                            | PASS     |        |
| functional_artifacts      | outputs/risk_limit_policy_validation.csv    | True                            | PASS     |        |
| functional_artifacts      | outputs/risk_limit_policy_comparison.csv    | True                            | PASS     |        |
| functional_artifacts      | outputs/action_recommendation_log.csv       | True                            | PASS     |        |
| functional_artifacts      | outputs/operational_experiment_summary.csv  | True                            | PASS     |        |
| functional_artifacts      | reports/trained_var_overlay_report.md       | True                            | PASS     |        |
| functional_artifacts      | reports/daily_risk_operations_experiment.md | True                            | PASS     |        |
| run_summary               | data_source                                 | cached_public_compatible_sample | PASS     |        |
| run_summary               | mortgage_source                             | cached_public_compatible_sample | PASS     |        |
| run_summary               | n_risk_factor_days                          | 899                             | PASS     |        |
| run_summary               | n_corporate_bonds                           | 240                             | PASS     |        |
| run_summary               | n_mortgage_loans                            | 800                             | PASS     |        |
| run_summary               | historical_var_99                           | 3542252.5465472406              | PASS     |        |
| run_summary               | historical_es_99                            | 4653114.865355467               | PASS     |        |
| run_summary               | stressed_var_99                             | 5226356.987262229               | PASS     |        |
| run_summary               | kupiec_exception_rate                       | 0.0                             | PASS     |        |
| run_summary               | false_safe_rate                             | 0.0                             | PASS     |        |
| run_summary               | release_status                              | PASS                            | PASS     |        |
| mortgage_sample_quality   | loan_rows                                   | 800                             | REVIEW   |        |
| mortgage_sample_quality   | mean_fico                                   | 719.836                         | PASS     |        |
| mortgage_sample_quality   | min_fico                                    | 560.0                           | PASS     |        |
| mortgage_sample_quality   | mean_ltv                                    | 76.211                          | PASS     |        |
| backtesting               | backtesting_rows                            | 649                             | PASS     |        |
| backtesting               | exception_mean                              | 0.015408                        | PASS     |        |
| backtesting               | exception_severity_mean                     | 20106.365864                    | PASS     |        |
| challenger_selection      | candidate_models                            | 3                               | PASS     |        |
| challenger_selection      | selected_model_count                        | 1                               | PASS     |        |
| pnl_attribution           | rows                                        | 1                               | PASS     |        |
| pnl_attribution           | actual_hypothetical_corr                    | 0.9997815283987312              | PASS     |        |
| pnl_attribution           | correlation_gate                            | 0.9                             | PASS     |        |
| pnl_attribution           | pla_proxy_status                            | PASS                            | PASS     |        |
| frtb_inspired_diagnostics | rows                                        | 3                               | PASS     |        |
| reverse_stress            | rows                                        | 6                               | PASS     |        |
| trained_var_overlay       | evaluation_rows                             | 6                               | PASS     |        |
| trained_var_overlay       | test_vanilla_exception_rate                 | 0.0                             | PASS     |        |
| trained_var_overlay       | test_trained_exception_rate                 | 0.0                             | PASS     |        |
| trained_var_overlay       | trained_overlay_exception_improvement       | 0.0                             | PASS     |        |
| trained_var_overlay       | test_vanilla_false_safe_days                | 0                               | PASS     |        |
| trained_var_overlay       | test_trained_false_safe_days                | 0                               | PASS     |        |
| daily_operations          | summary_rows                                | 11                              | PASS     |        |
| daily_operations          | selected_operations_policy                  | vanilla_var                     | PASS     |        |
| daily_operations          | operations_red_days                         | 0                               | PASS     |        |
| daily_operations          | operations_amber_days                       | 0                               | PASS     |        |
| daily_operations          | operations_green_days                       | 130                             | PASS     |        |
| daily_operations          | policy_comparison_rows                      | 6                               | PASS     |        |
| daily_operations          | required_policy_set_present                 | True                            | PASS     |        |
| daily_operations          | vanilla_exception_rate                      | 0.0                             | PASS     |        |
| daily_operations          | selected_policy_exception_rate              | 0.0                             | PASS     |        |
| daily_operations          | vanilla_false_safe_days                     | 0                               | PASS     |        |
| daily_operations          | selected_policy_false_safe_days             | 0                               | PASS     |        |

## Interpretation

The current pipeline evaluated 800 mortgage proxy rows. The row-count review threshold is 1,000. Separate loan disclosure reports do not establish which inputs were used in this run. The policy comparison covers test dates only. A zero baseline breach count cannot establish a relative reduction.

## Claim boundary

- No proprietary JPMC data.
- No real trading-desk portfolio.
- No official Freddie Mac performance model replication.
- No production securitized-products valuation.
- No regulatory capital certification.

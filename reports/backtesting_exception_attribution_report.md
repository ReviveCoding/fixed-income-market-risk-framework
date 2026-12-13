# Backtesting Exception Attribution Report

## Traffic-light diagnostic

The most recent 250 VaR observations had 0 exceptions, exception rate 0.0, and review status `green`. This is a review proxy, not a formal regulatory capital calculation.

## Dominant-factor attribution

| dominant_factor   | market_health_state   |   exceptions |     avg_severity |   max_severity |   exception_share |
|:------------------|:----------------------|-------------:|-----------------:|---------------:|------------------:|
| corporate_credit  | stressed              |            6 |      1.12823e+06 |    3.45217e+06 |               0.6 |
| corporate_credit  | elevated              |            2 |      2.31326e+06 |    3.6437e+06  |               0.2 |
| corporate_credit  | normal                |            2 | 826565           |    1.10216e+06 |               0.2 |

## VaR stability diagnostics

|   lookback_days |      var_99 |       es_99 |   bootstrap_var_p05 |   bootstrap_var_p95 |   bootstrap_ci_width |   relative_delta_vs_longest |
|----------------:|------------:|------------:|--------------------:|--------------------:|---------------------:|----------------------------:|
|             125 | 2.22071e+06 | 2.49464e+06 |         1.69223e+06 |         2.72287e+06 |          1.03063e+06 |                  -0.40077   |
|             250 | 2.17311e+06 | 2.45718e+06 |         1.95443e+06 |         2.55597e+06 |     601539           |                  -0.413614  |
|             500 | 4.00056e+06 | 5.31062e+06 |         3.54101e+06 |         4.83214e+06 |          1.29113e+06 |                   0.0795005 |
|             750 | 3.70593e+06 | 4.77678e+06 |         3.39983e+06 |         4.11995e+06 |     720122           |                   0         |

## Use

This report helps explain whether VaR breaches are dominated by rates, corporate credit spreads, securitized proxy losses, or stressed market-health regimes.

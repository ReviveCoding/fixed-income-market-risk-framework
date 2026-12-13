# Reverse Stress Testing Report

## Purpose

Estimates shock multipliers required for scenario stress losses to exceed VaR/ES thresholds, helping identify scenarios that are already near the tail-loss boundary.

## Reverse stress table

| scenario                        |   base_total_stress_loss |   multiplier_to_var_99 |   multiplier_to_es_99 | reverse_stress_priority   |
|:--------------------------------|-------------------------:|-----------------------:|----------------------:|:--------------------------|
| hy_spread_widen_250bp           |              8.76281e+07 |              0.0404237 |             0.0531007 | already_beyond_es         |
| liquidity_spread_shock          |              5.31407e+07 |              0.066658  |             0.0875621 | already_beyond_es         |
| mortgage_default_severity_shock |              3.59456e+07 |              0.0985447 |             0.129449  | already_beyond_es         |
| parallel_rate_up_100bp          |              3.49734e+07 |              0.101284  |             0.133047  | already_beyond_es         |
| curve_shock_proxy               |              2.8076e+07  |              0.126167  |             0.165733  | already_beyond_es         |
| ig_spread_widen_75bp            |              2.63273e+07 |              0.134547  |             0.176741  | already_beyond_es         |

## Use

This supports risk-manager discussion about which scenario families require closer monitoring.

# Trained VaR Overlay Report

## Status

PASS

## Model

A lightweight ridge-style closed-form regression model was trained to predict a conservative next-day VaR multiplier from lagged market-risk state features.

## Selected alpha

50.0

## Features

log_var_99, rolling_vol, abs_loss_lag1, loss_to_var_lag1, rolling_exception_20, rolling_exception_60, rolling_loss_p95_60, vol_to_var, credit_loss_share, securitized_loss_share, mht, state_elevated

## Evaluation

| split      | policy              |   observations |   exception_rate |   exception_count |   mean_utilization |   p95_utilization |   false_safe_days |   avg_overconservatism |   review_burden_amber_red |   red_days |   amber_days |
|:-----------|:--------------------|---------------:|-----------------:|------------------:|-------------------:|------------------:|------------------:|-----------------------:|--------------------------:|-----------:|-------------:|
| train      | vanilla_var         |            387 |        0.0439276 |                17 |           0.41662  |          0.971736 |                17 |              0         |                        37 |         17 |           20 |
| train      | trained_var_overlay |            387 |        0.0413437 |                16 |           0.409751 |          0.960397 |                16 |              0.0145085 |                        35 |         16 |           19 |
| validation | vanilla_var         |            128 |        0         |                 0 |           0.149698 |          0.387956 |                 0 |              0         |                         0 |          0 |            0 |
| validation | trained_var_overlay |            128 |        0         |                 0 |           0.145699 |          0.380256 |                 0 |              0.0283335 |                         0 |          0 |            0 |
| test       | vanilla_var         |            130 |        0         |                 0 |           0.191195 |          0.578125 |                 0 |              0         |                         0 |          0 |            0 |
| test       | trained_var_overlay |            130 |        0         |                 0 |           0.185428 |          0.56322  |                 0 |              0.0326718 |                         0 |          0 |            0 |

## Claim boundary

This is a local/offline challenger overlay trained on public-compatible and synthetic-portfolio risk outputs. It is not a production bank model, not a regulatory capital model, and not trained on proprietary trading-desk data.

# P&L Attribution Proxy Report

## Purpose

Adds an actual-vs-hypothetical P&L proxy to support model-performance discussion. This is not desk P&L and is used only as an offline review artifact.

## Summary

Actual/hypothetical correlation: 0.9997815283987312; p95 unexplained ratio: 0.1184885691831973; status: `PASS`.

## Sample rows

| date       |   actual_pnl_proxy |   hypothetical_pnl_proxy |   unexplained_pnl_proxy |   absolute_unexplained_ratio | dominant_loss_factor   |
|:-----------|-------------------:|-------------------------:|------------------------:|-----------------------------:|:-----------------------|
| 2022-12-26 |   838824           |         856437           |               -17612.1  |                    0.018105  | rates                  |
| 2022-12-27 |    29004.1         |          23661.9         |                 5342.14 |                    0.0381572 | rates                  |
| 2022-12-28 |        2.63713e+06 |              2.67924e+06 |               -42110    |                    0.0150631 | corporate_credit       |
| 2022-12-29 |       -1.26887e+06 |             -1.29986e+06 |                30994.6  |                    0.0218857 | corporate_credit       |
| 2022-12-30 |   137529           |         123355           |                14174    |                    0.0591331 | rates                  |
| 2023-01-02 |   498082           |         504568           |                -6485.23 |                    0.0104447 | corporate_credit       |
| 2023-01-03 |   554229           |         561156           |                -6927.17 |                    0.0102246 | corporate_credit       |
| 2023-01-04 |   201611           |         194864           |                 6746.99 |                    0.0216802 | corporate_credit       |

## Use

This helps explain whether modeled risk-factor losses explain proxy P&L and where unmodeled residuals may require compensating controls.

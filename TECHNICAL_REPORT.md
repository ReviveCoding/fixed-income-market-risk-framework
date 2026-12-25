# Exception frequency and clustering in fixed-income risk backtests

Technical report · fixed-income-market-risk-framework

A rolling 99% value-at-risk forecast can miss its target in two ways. Losses may exceed the bound too often, or exceedances may arrive together. The backtest examines frequency and dependence separately for an offline portfolio of corporate-credit and securitized-product proxies.

## Forecast and data conventions

Use the previous 250 days to form a bound and compare the next signed loss with it. Let $I_t$ equal one when loss exceeds the forecast. The Kupiec statistic compares the observed exception fraction with 0.01. The Christoffersen independence test compares next-day exception probabilities after an exception and after an ordinary day.

The signed-loss correction uses the first 60% of eligible dates for fitting, 20% for selection and the last 20% for gating. The operations simulation uses absolute next-day moves and removes a boundary origin at each split. Combining those exception counts would mix targets.

## Backtest arithmetic

| Previous day | Next day below or at limit | Next day above limit |
| --- | ---: | ---: |
| Below or at limit | 629 | 9 |
| Above limit | 9 | 1 |

The series has 649 observations and 648 transitions. Ten exceptions imply 1.541% observed frequency versus 6.49 expected exceptions under nominal coverage. The frequency test gives $p=0.200$. Conditional frequencies are 9/638 and 1/10. The independence test gives $p=0.138$. Only ten transitions start after an exception, so a single consecutive pair materially changes the latter estimate. Neither test rejects at 5%, and neither establishes tail-loss severity.

## Reproduction and scope

Run `python scripts/run_pipeline.py` and reconcile the exception log with the four transition counts. Inspect stress losses separately from exceedance frequency. Record the input mode because the pipeline supports cached data and a synthetic fallback. The proxy portfolios and sample results cannot establish calibration on a live trading book.

## Source record

- [Project documentation at ba2ef3b63](https://github.com/ReviveCoding/fixed-income-market-risk-framework/blob/ba2ef3b63635eb287dc46502f5d88d3c11ce5d20/README.md)
- [outputs/kupiec_christoffersen_results.csv](https://github.com/ReviveCoding/fixed-income-market-risk-framework/blob/ba2ef3b63635eb287dc46502f5d88d3c11ce5d20/outputs/kupiec_christoffersen_results.csv)
- [reports/model_validation_memo.md](https://github.com/ReviveCoding/fixed-income-market-risk-framework/blob/ba2ef3b63635eb287dc46502f5d88d3c11ce5d20/reports/model_validation_memo.md)
- [outputs/backtesting_exceptions.csv](https://github.com/ReviveCoding/fixed-income-market-risk-framework/blob/ba2ef3b63635eb287dc46502f5d88d3c11ce5d20/outputs/backtesting_exceptions.csv)

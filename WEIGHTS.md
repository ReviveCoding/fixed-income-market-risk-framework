# Final ridge coefficients for the VaR overlay study

The release contains the twelve regression coefficients, training means and scales, intercept and clipping limits for the fitted next-day multiplier. The comparison retained the original VaR policy. The overlay remains a research model for a synthetic portfolio.

[trained_var_overlay_model.json](https://github.com/ReviveCoding/fixed-income-market-risk-framework/releases/download/weights-overlay-v1/trained_var_overlay_model.json) · [SHA256SUMS](https://github.com/ReviveCoding/fixed-income-market-risk-framework/releases/download/weights-overlay-v1/SHA256SUMS)

From the download directory, run `sha256sum --ignore-missing -c SHA256SUMS` on Linux to check the files you downloaded.

## Score an input file

From the repository root in a Python 3.11 environment, install the dependencies and download the JSON into this directory. The default model in `outputs/` has the same bytes.

```bash
python -m pip install -r requirements.txt
python scripts/infer_overlay.py --example > features.csv
python scripts/infer_overlay.py --weights trained_var_overlay_model.json --csv features.csv
python scripts/infer_overlay.py --weights trained_var_overlay_model.json --replay
```

The example uses the training means, so the result equals the intercept, approximately 1.01378648. Use the twelve columns printed by `--example` for other rows. Construct them at the forecast origin using [the feature definitions](scripts/train_var_overlay_and_ops.py). The score is a multiplier bounded between 1 and 1.8. Multiply it by the next session's baseline VaR computed using information through the close.

## Reproduce the chronological evaluation

Run `--replay` in a clean checkout. It rebuilds the features from the archived loss panel and backtest, checks all 647 dates and predictions, and recomputes the [six evaluation rows](outputs/trained_var_overlay_evaluation.csv). Training, validation and test contain 387, 128 and 130 observations. Two boundary dates have predictions but do not enter the metrics.

The study measured absolute next-day moves. In the test period both policies recorded zero exceptions. Average utilization was 0.185428 with the overlay and 0.191195 with the baseline. These data do not establish a reduction in exceptions.

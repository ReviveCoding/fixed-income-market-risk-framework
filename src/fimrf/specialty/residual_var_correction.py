from __future__ import annotations

import numpy as np
import pandas as pd


def split_backtest(backtest_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split on the date of the realized loss, after the VaR warm-up."""
    df = backtest_df.sort_values("date")
    if len(df) < 5 or df.date.isna().any() or df.date.duplicated().any():
        raise ValueError("Need at least five unique backtest dates")
    first, second = int(0.60 * len(df)), int(0.80 * len(df))
    return df.iloc[:first].copy(), df.iloc[first:second].copy(), df.iloc[second:].copy()


def fit_correction(train: pd.DataFrame, max_multiplier: float = 1.40) -> float:
    """Estimate the bounded severity and rate uplift on past breaches."""
    if not np.isfinite(max_multiplier) or max_multiplier < 1.0:
        raise ValueError("The multiplier cap must be finite and at least one")
    valid = train.loc[train["var_99"] > 0]
    if valid.empty or not np.isfinite(valid[["var_99", "total_loss"]]).all().all():
        raise ValueError("Need finite losses and positive VaR for calibration")
    breached = valid["total_loss"] > valid["var_99"]
    if not breached.any():
        return 1.0
    ratios = valid.loc[breached, "total_loss"] / valid.loc[breached, "var_99"]
    rate_multiplier = 1.0 + max(float(breached.mean()) - 0.01, 0.0) * 10.0
    return float(min(max_multiplier, max(rate_multiplier, np.quantile(ratios, 0.75) * 1.02)))


def residual_var_correction(backtest_df: pd.DataFrame, max_multiplier: float = 1.40) -> tuple[pd.DataFrame, float]:
    """Return only forward predictions. The same multiplier applies to validation and test."""
    train, validation, test = split_backtest(backtest_df)
    multiplier = fit_correction(train, max_multiplier)
    df = pd.concat([validation.assign(split="validation"), test.assign(split="test")])
    df["corrected_var_99"] = df["var_99"] * multiplier
    df["corrected_exception"] = df["total_loss"] > df["corrected_var_99"]
    df["correction_method"] = "bounded_empirical_breach_ratio_q75"
    return df, multiplier

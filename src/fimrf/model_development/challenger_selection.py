from __future__ import annotations

import pandas as pd

from fimrf.risk_models.var import historical_var, monte_carlo_var, stressed_var
from fimrf.specialty.residual_var_correction import residual_var_correction
from fimrf.specialty.conservative_risk_envelope import conservative_envelope, false_safe_metrics


def challenger_selection(backtest_df: pd.DataFrame, corrected_df: pd.DataFrame, envelope: float, false_safe: dict) -> pd.DataFrame:
    """Rank candidate VaR model variants using transparent review metrics."""
    if backtest_df.empty:
        return pd.DataFrame(columns=["candidate", "exception_rate", "false_safe_rate", "coverage_overreach_proxy", "review_score", "selected"])
    base_rate = float(backtest_df["exception"].mean())
    if not corrected_df.index.equals(backtest_df.index):
        raise ValueError("Comparison requires aligned evaluation dates")
    corr_rate = float(corrected_df["corrected_exception"].mean())
    env_rate = float((backtest_df["total_loss"] > envelope).mean())
    # Overreach proxy rewards lower exceptions but penalizes unnecessary conservatism.
    rows = [
        {"candidate": "vanilla_historical_var", "exception_rate": base_rate, "false_safe_rate": base_rate, "coverage_overreach_proxy": 0.000, "complexity_penalty": 0.00},
        {"candidate": "residual_corrected_var", "exception_rate": corr_rate, "false_safe_rate": corr_rate, "coverage_overreach_proxy": max(0.0, float((corrected_df["corrected_var_99"] / backtest_df["var_99"]).median()) - 1.0), "complexity_penalty": 0.004},
        {"candidate": "conservative_tail_envelope", "exception_rate": env_rate, "false_safe_rate": float(false_safe["false_safe_rate"]), "coverage_overreach_proxy": max(0.0, float(false_safe["coverage_overreach_ratio"]) - 1.0), "complexity_penalty": 0.02},
    ]
    out = pd.DataFrame(rows)
    out["target_exception_rate"] = 0.01
    out["exception_excess"] = (out["exception_rate"] - out["target_exception_rate"]).clip(lower=0.0)
    out["exception_shortfall"] = (out["target_exception_rate"] - out["exception_rate"]).clip(lower=0.0)
    # Penalize undercoverage more heavily than modest conservatism; this is closer to
    # market-risk review priorities where false-safe risk is worse than mild overreach.
    out["review_score"] = out["exception_excess"] * 2.0 + out["exception_shortfall"] * 0.35 + out["false_safe_rate"] * 0.30 + out["coverage_overreach_proxy"] * 0.25 + out["complexity_penalty"]
    best_idx = out["review_score"].idxmin()
    out["selected"] = False
    out.loc[best_idx, "selected"] = True
    out["selection_rationale"] = out.apply(
        lambda r: "selected champion for review" if r["selected"] else "retained as challenger / benchmark", axis=1
    )
    return out.sort_values("review_score")


def evaluate_challengers(losses: pd.DataFrame, backtest: pd.DataFrame, window: int = 250):
    """Freeze calibration on train, rank on validation and evaluate on test."""

    corrected, multiplier = residual_var_correction(backtest)
    validation = corrected.loc[corrected["split"].eq("validation")]
    test = corrected.loc[corrected["split"].eq("test")]
    history = losses.loc[losses["date"] < validation["date"].min()].sort_values("date")
    x = history["total_loss"]
    envelope = conservative_envelope(pd.DataFrame([{
        "historical_var_99": historical_var(x),
        "mc_gaussian_var_99": monte_carlo_var(x)[0],
        "mc_student_t_var_99": monte_carlo_var(x, student_t_df=5)[0],
        "stressed_var_99": stressed_var(history, window=window)["stressed_var"],
    }]))
    ranked = challenger_selection(validation, validation, envelope, false_safe_metrics(validation, envelope))
    ranked["selection_split"] = "validation"
    ranked["validation_days"] = len(validation)
    ranked["test_days"] = len(test)
    rates = {
        "vanilla_historical_var": test["exception"].mean(),
        "residual_corrected_var": test["corrected_exception"].mean(),
        "conservative_tail_envelope": (test["total_loss"] > envelope).mean(),
    }
    ranked["test_exception_rate"] = ranked["candidate"].map(rates)
    return corrected, multiplier, envelope, ranked

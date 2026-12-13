from __future__ import annotations

import numpy as np
import pandas as pd


def assign_market_health_timestep(losses: pd.DataFrame, loss_col: str = "total_loss", window: int = 63) -> pd.DataFrame:
    """State at the start of a day uses only earlier daily observations."""
    df = losses.copy().sort_values("date")
    if df["date"].isna().any() or df["date"].duplicated().any():
        raise ValueError("Expected one observation per market date")
    if window < 2:
        raise ValueError("Volatility needs at least two observations")
    vol = df[loss_col].shift(1).rolling(window, min_periods=min(10, window)).std()
    history = vol.shift(1).expanding(min_periods=1)
    q1, q2 = history.quantile(0.50), history.quantile(0.85)
    df["rolling_vol"] = vol
    df["market_health_state"] = np.select(
        [vol.isna() | q2.isna(), vol <= q1, vol <= q2],
        ["warmup", "normal", "elevated"], default="stressed",
    )
    df["market_health_timestep"] = df.groupby("market_health_state").cumcount() + 1
    return df

"""Perturb future prices and outcomes, then check all earlier choices."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd
import pytest

from fimrf.backtesting.tests import rolling_var_backtest
from fimrf.data_ingestion.synthetic_fallback import generate_market_data
from fimrf.model_development.challenger_selection import evaluate_challengers
from fimrf.model_development.release_gate import decide_release
from fimrf.pipeline import run_pipeline
from fimrf.specialty.market_health_timestep import assign_market_health_timestep
from fimrf.specialty.residual_var_correction import split_backtest


def test_market_state_is_point_in_time():
    losses = pd.DataFrame({"date": pd.bdate_range("2024-01-01", periods=150),
                           "total_loss": np.random.default_rng(4).normal(size=150)})
    before = assign_market_health_timestep(losses, window=20)
    assert before.rolling_vol[:10].isna().all()
    assert before.market_health_state[:11].eq("warmup").all()
    losses.loc[64:, "total_loss"] *= 1000
    after = assign_market_health_timestep(losses, window=20)
    pd.testing.assert_frame_equal(before.loc[:64].drop(columns="total_loss"),
                                  after.loc[:64].drop(columns="total_loss"))
    with pytest.raises(ValueError, match="one observation"):
        assign_market_health_timestep(pd.concat([losses, losses.tail(1)]))


def test_calibration_and_ranking_do_not_see_test_losses():
    losses = pd.DataFrame({"date": pd.bdate_range("2023-01-01", periods=320),
                           "total_loss": np.random.default_rng(9).normal(size=320)})
    bt, _ = rolling_var_backtest(losses, window=20)
    train, val, test = split_backtest(bt)
    assert train.date.max() < val.date.min() <= val.date.max() < test.date.min()
    corrected, multiplier, envelope, ranking = evaluate_challengers(losses, bt, 20)
    assert set(corrected.date) == set(val.date) | set(test.date)
    assert ranking.loc[ranking.candidate.eq("conservative_tail_envelope"),
                       "exception_rate"].item() == (val.total_loss > envelope).mean()
    losses.loc[losses.date >= test.date.min(), "total_loss"] = 1000.0
    changed, _ = rolling_var_backtest(losses, window=20)
    _, new_multiplier, new_envelope, new_ranking = evaluate_challengers(losses, changed, 20)
    assert (multiplier, envelope) == (new_multiplier, new_envelope)
    pd.testing.assert_frame_equal(ranking.drop(columns="test_exception_rate"),
                                  new_ranking.drop(columns="test_exception_rate"))
    assert not ranking.test_exception_rate.equals(new_ranking.test_exception_rate)


def test_missing_evidence_blocks_release():
    assert decide_release({}, np.nan, 15)[0] == "BLOCK"
    for bad in (True, np.inf, np.nan, -0.1, None):
        summary = {"kupiec_exception_rate": bad, "kupiec_p_value": 0.5}
        assert decide_release(summary, 0, 8)[0] == "BLOCK"


def test_end_to_end_future_marks_do_not_change_fit_or_policy(tmp_path):
    cache = tmp_path / "data/cached_samples"
    cache.mkdir(parents=True)
    rates, spreads = generate_market_data(n_days=500)
    spreads.to_csv(cache / "oas_sample.csv", index=False)
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    overlay = scripts / "train_var_overlay_and_ops.py"
    shutil.copy(Path(__file__).resolve().parents[1] / "scripts" / overlay.name, overlay)
    out = tmp_path / "outputs"

    def run():
        rates.to_csv(cache / "rates_sample.csv", index=False)
        run_pipeline(tmp_path)
        subprocess.run([sys.executable, str(overlay)], cwd=tmp_path, check=True,
                       env={**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")})
        release = json.loads((out / "release_decision.json").read_text())
        ranked = pd.read_csv(out / "challenger_model_selection.csv")
        winner = ranked.loc[ranked.selected].iloc[0]
        assert release["candidate"] == winner.candidate
        assert release["kupiec_n"] == winner.test_days
        assert release["kupiec_exception_rate"] == pytest.approx(winner.test_exception_rate)
        return (json.loads((out / "trained_var_overlay_model.json").read_text()),
                pd.read_csv(out / "portfolio_loss_panel.csv"),
                pd.read_csv(out / "daily_risk_operations_log.csv"),
                pd.read_csv(out / "risk_limit_policy_validation.csv"))

    model, panel, log, valid = run()
    assert log.split.eq("test").all()
    assert model["validation_last_outcome"] < model["test_first_origin"]
    assert log.date.min() == model["test_first_origin"]
    assert (log.date < log.target_date).all()
    rates.loc[rates.index[-1], "DGS5"] += 25.0
    next_model, next_panel, next_log, next_valid = run()
    assert next_model == model
    pd.testing.assert_frame_equal(panel.iloc[:-1], next_panel.iloc[:-1])
    pd.testing.assert_frame_equal(valid, next_valid)
    pd.testing.assert_series_equal(log.selected_policy_var_99, next_log.selected_policy_var_99)
    assert not log.next_day_loss.equals(next_log.next_day_loss)

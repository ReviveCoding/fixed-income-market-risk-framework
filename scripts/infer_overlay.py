"""Score the final study fit and verify the original chronological evaluation."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "outputs"
SHA = "05d3da3ceb5d272a1b50738f87fd78212e201817ab8dbc29bf34200238b629d0"


def score(frame, model):
    names = model["features"]
    x = frame[names].to_numpy(dtype=float)
    if not len(x) or not np.isfinite(x).all():
        raise ValueError("Expected finite rows with the twelve study features")
    mean, std, coeff = (np.array([model[k][f] for f in names])
                        for k in ("feature_mean", "feature_std", "coefficients"))
    return np.clip(model["intercept"] + ((x - mean) / std) @ coeff, *model["prediction_clip"])


def replay(model):
    from train_var_overlay_and_ops import build_features, chronological_split, evaluate_policy, read_inputs

    frame, names = build_features(read_inputs())
    if names != model["features"]:
        raise ValueError("Feature order changed")
    ref = pd.read_csv(DATA / "trained_var_overlay_predictions.csv", parse_dates=["date", "target_date"])
    splits = chronological_split(len(frame))
    frame["split"] = "purged"
    for idx, split in zip(splits, ("train", "validation", "test")):
        frame.loc[idx, "split"] = split
    cols = ["date", "target_date", "split"]
    pd.testing.assert_frame_equal(frame[cols], ref[cols], check_dtype=False)
    pred = score(frame, model)
    np.testing.assert_allclose(pred, ref.predicted_var_multiplier, rtol=0, atol=1e-10)
    frame["overlay"] = pred * frame.var_99
    np.testing.assert_allclose(frame.overlay, ref.trained_overlay_var_99, rtol=1e-10)
    table = pd.read_csv(DATA / "trained_var_overlay_evaluation.csv").set_index(["split", "policy"])
    for split in ("train", "validation", "test"):
        part = frame[frame.split == split]
        for policy, col in (("vanilla_var", "var_99"), ("trained_var_overlay", "overlay")):
            actual = evaluate_policy(part.next_day_loss, part[col], part.var_99)
            expected = table.loc[(split, policy)]
            np.testing.assert_allclose([actual[k] for k in expected.index], expected.values,
                                       rtol=0, atol=1e-10)
            print(split, policy, actual["observations"], actual["exception_count"], actual["mean_utilization"])
    print(f"Verified {len(frame)} multipliers and six evaluation rows.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--weights", type=Path, default=DATA / "trained_var_overlay_model.json")
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--csv", type=Path)
    mode.add_argument("--example", action="store_true")
    mode.add_argument("--replay", action="store_true")
    args = cli.parse_args()
    raw = args.weights.read_bytes()
    # Git on Windows can convert LF to CRLF in the tracked JSON.
    if hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest() != SHA:
        cli.error("Unexpected model digest")
    model = json.loads(raw)
    if args.replay:
        replay(model)
    elif args.example:
        pd.DataFrame([model["feature_mean"]])[model["features"]].to_csv(sys.stdout, index=False)
    else:
        frame = pd.read_csv(args.csv)
        missing = set(model["features"]) - set(frame)
        if missing:
            cli.error("Missing features " + ", ".join(sorted(missing)))
        pd.DataFrame({"multiplier": score(frame, model)}).to_csv(sys.stdout, index_label="row")


if __name__ == "__main__":
    main()

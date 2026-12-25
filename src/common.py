"""Shared paths, constants and the cluster bootstrap."""
import json, os, re
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = Path(os.environ.get("RAW_DATA", ROOT / "data" / "raw"))
OUT = ROOT / "results"; OUT.mkdir(exist_ok=True)
CONFIG = json.load(open(ROOT / "config" / "experiment.json"))
SEED, B = CONFIG["seed"], CONFIG["bootstrap_samples"]
TAU2 = RAW / "tau2-bench" / "data" / "tau2"
TAU1 = RAW / "tau-bench"
DOJO = RAW / "agentdojo"

def boot_ratio(df, num, den, cluster, reps=B, seed=SEED):
    """Ratio of sums sum(num)/sum(den) with a percentile cluster bootstrap interval."""
    g = df.groupby(cluster)[[num, den]].sum().to_numpy(float) if num != den else None
    idx = np.random.default_rng(seed).integers(0, len(g), (reps, len(g)))
    s = g[idx].sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = s[:, 0] / s[:, 1]
    lo, hi = np.nanpercentile(r, [2.5, 97.5])
    n, d = g.sum(0)
    return dict(numerator=int(n), denominator=int(d), clusters=len(g), estimate=n / d if d else np.nan, ci_low=lo, ci_high=hi)

def rate(df, col, cluster):
    d = df.assign(_n=df[col].astype(int), _d=1)
    return boot_ratio(d, "_n", "_d", cluster)

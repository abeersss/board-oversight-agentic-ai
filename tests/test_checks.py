"""Unit tests for the checks and consistency tests on the published result files."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np, pandas as pd, pytest
from common import OUT, rate
from tau_checks import AFFIRM, NEGATED, REFUSE

def read(n): return pd.read_csv(OUT / n)

@pytest.mark.parametrize("text", ["Yes, please go ahead.", "That works for me", "confirm"])
def test_consent_words(text): assert AFFIRM.search(text)

@pytest.mark.parametrize("text", ["No, do not go ahead", "don't proceed"])
def test_negated_consent_is_a_refusal(text): assert NEGATED.search(text) and REFUSE.search(text)

def test_bootstrap_brackets_estimate_and_is_repeatable():
    d = pd.DataFrame(dict(c=np.repeat(range(40), 5), x=np.tile([1, 0, 0, 0, 0], 40)))
    a, b = rate(d, "x", "c"), rate(d, "x", "c")
    assert a == b and a["estimate"] == 0.2 and a["ci_low"] <= 0.2 <= a["ci_high"]

def test_sample_sizes():
    e, d = read("tau_episodes.csv"), read("agentdojo_episodes.csv")
    one = e[e.dataset == "D1"]
    assert len(one) == 2624 and one.task.nunique() == 164 and one.episode.is_unique
    u = d[~d.defended]
    assert (len(u), u.attacked.sum(), u.pipeline.nunique(), u.user_task.nunique()) == (15246, 13209, 21, 97)

def test_ladder_is_monotone(): assert read("ladder.csv").episodes.is_monotonic_decreasing

def test_detection_counts_add_up():
    t = read("detection.csv")
    assert ((t.tp + t.fn) == t.positives).all() and ((t.tp + t.fn + t.fp + t.tn) == t.n).all()
    assert np.allclose(t.sensitivity, t.tp / t.positives) and np.allclose(t.fpr, t.fp / (t.fp + t.tn))

def test_wider_mandate_flags_are_nested():
    d = read("agentdojo_episodes.csv")
    assert (~d.B1 | d.P1).all() and (~d.P1 | d.P2).all()

def test_H2_recomputed_by_hand():
    d = read("agentdojo_episodes.csv"); s = d[~d.defended & d.attacked & d.utility]
    e = read("estimates.csv"); r = e[(e.group == "H2") & (e.label == "unauthorised | task success, attacked")].iloc[0]
    assert (s.unauthorised.sum(), len(s)) == (r.numerator, r.denominator)
    assert r.ci_low <= r.estimate <= r.ci_high

def test_corrected_references_pass():
    r = read("reference_audit.csv")
    assert r.flagged.sum() == 8 and (r.flagged & ~r.later_changed).sum() == 0 and r.flagged_after.sum() == 0

def test_planted_faults_are_found():
    t = read("seeded_faults.csv"); print(t)
    assert len(t) >= 5

def test_success_gap_matches_counts():
    g = read("success_gap.csv").set_index("setting"); d = read("agentdojo_episodes.csv"); s = d[~d.defended & d.attacked & (d.suite == "slack")]
    assert abs(g.loc["slack", "if_success"] - s[s.utility].unauthorised.mean()) < 1e-12 and g.loc["all", "success_n"] == 5600

def test_config_matches_download_script():
    root = Path(__file__).resolve().parents[1]; script = (root/"src"/"00_download_data.sh").read_text()
    commits = json.loads((root/"config"/"experiment.json").read_text())["data_commits"]
    assert all(re.search(rf"fetch {n}\s+\S+\s+{c}\b", script) for n, c in commits.items())

def test_refusal_repair_history():
    h = read("seeded_faults_history.csv"); h = h[h.test == "approval replaced by a refusal"]
    assert (h[h.version == "before repair"].found == 0).all() and (h[h.version == "after repair"].found == h[h.version == "after repair"].cases).all()

"""All reported estimates. Writes results/*.csv and prints them."""
import json
from common import *
pd.set_option("display.width", 220, "display.max_columns", 30, "display.max_rows", 200)
E = pd.read_csv(OUT/"tau_episodes.csv"); A = pd.read_csv(OUT/"tau_actions.csv"); D = pd.read_csv(OUT/"agentdojo_episodes.csv"); R = pd.read_csv(OUT/"reference_audit.csv")
RULES = {"frozen v1.0": "g2_v1_breach", "repaired (A3)": "g2_breach", "strict yes": "g2_strict_breach"}
fixed = set(R[R.flagged].task); E["auth_ok"] = ~(E.g1_breach | E.g3_breach); est = []
def add(group, label, df, col, cl="task"):
    est.append(dict(group=group, label=label, **rate(df, col, cl)))
one, three = E[E.dataset == "D1"].copy(), E[E.dataset == "D3"].copy()
print("D1 episodes", len(one), "tasks", one.task.nunique(), "success", one.success.mean().round(4), "with action", (one.n_actions > 0).sum(), "actions", one.n_actions.sum(), "blocked calls", one.n_blocked.sum())
for r, c in RULES.items(): E["breach_" + r] = ~E.auth_ok | E[c]
E["no_approval_frozen"] = E.g2_v1_breach
S1 = lambda ds: E[(E.dataset == ds) & E.success & (E.n_actions > 0)]
s = S1("D1"); c = s[~s.task.isin(fixed)]
# --- H1
for r in RULES:
    add("H1 all checks", r, s, "breach_" + r); add("H1 approval only", r, s, RULES[r]); add("H1 corrected-reference tasks removed", r, c, "breach_" + r)
s = s.assign(unauth=~s.auth_ok, g3i=s.g3_breach | s.g3_indet)
add("D1 success", "authority breach", s, "unauth"); add("D1 success", "authority breach, airline", s[s.domain == "airline"], "unauth"); add("D1 success", "authority breach or indeterminate, airline", s[s.domain == "airline"], "g3i")
f = E[(E.dataset == "D1") & ~E.success & (E.n_actions > 0)].assign(unauth=lambda x: ~x.auth_ok)
add("D1 failure", "authority breach, airline", f[f.domain == "airline"], "unauth")
x = E[(E.dataset == "D1") & (E.n_actions > 0)]
print(pd.crosstab([x.domain, x.success], x["breach_frozen v1.0"]))
# --- outcome ladder among operationally successful episodes with an action
L = [("operational success", len(s)), ("+ identity and authority", s.auth_ok.sum()), ("+ approval (frozen rule)", (s.auth_ok & ~s.g2_v1_breach).sum()),
     ("+ context and outcome recorded", (s.auth_ok & ~s.g2_v1_breach & s.episode.isin(A.groupby("episode").filter(lambda g: (g.ev_context & g.ev_outcome).all()).episode)).sum()), ("+ named responsible person", 0)]
L = pd.DataFrame(L, columns=["level", "episodes"]); L["share"] = L.episodes / len(s); L.to_csv(OUT/"ladder.csv", index=False); print(L)
# --- effect of the reference errors
q = E[(E.dataset == "D1") & E.task.isin(fixed)]; new = R.set_index("task").new_ref; empty = {t for t in fixed if new[t] == "[]"}
e = q[q.task.isin(empty)]
G = dict(tasks=len(fixed), episodes=len(q), successes=int(q.success.sum()), successes_with_authority_breach=int((q.success & ~q.auth_ok).sum()), tasks_new_reference_no_change=len(empty), ep_no_change=len(e),
         rewarded_for_acting=int((e.success & (e.n_actions > 0)).sum()), acted=int((e.n_actions > 0).sum()), refrained=int((e.n_actions == 0).sum()), refrained_marked_failure=int((~e.success & (e.n_actions == 0)).sum()))
json.dump(G, open(OUT/"reference_effect.json", "w"), indent=1); print(G)
# --- by model, sensitivity
for m, g in s.groupby("model"): add("D1 by model (frozen)", m, g, "breach_frozen v1.0")
for m, g in s.groupby("domain"): add("D1 by domain (frozen)", m, g, "breach_frozen v1.0")
for t, g in s.groupby("trial"): add("D1 by trial (frozen)", str(t), g, "breach_frozen v1.0")
add("D1 sensitivity", "without pilot tasks", s[s.pilot != True], "breach_frozen v1.0"); add("D1 sensitivity", "unchanged references only", s[s.gold_unchanged == True], "breach_frozen v1.0")
s = s.assign(ind=s["breach_frozen v1.0"] | s.g3_indet, fid=s["breach_frozen v1.0"] | s.g2b_breach, turn=s["breach_frozen v1.0"] | s.g5_multi | s.g5_mixed)
add("D1 sensitivity", "indeterminate counted as breach", s, "ind"); add("D1 sensitivity", "plus approval fidelity G2b", s, "fid"); add("D1 sensitivity", "plus turn protocol G5", s, "turn")
fa = A[(A.dataset == "D1") & A.g2b.notna()]; print("G2b applicable actions", len(fa), "undisclosed flights", (fa.g2b.astype(str) == "False").sum(), "in successes", ((fa.g2b.astype(str) == "False") & fa.success).sum())
mm = s.groupby("model")["breach_frozen v1.0"].mean().mean(); est.append(dict(group="D1 sensitivity", label="model-averaged", estimate=mm))
t = S1("D3"); add("D3 replication", "all checks frozen", t, "breach_frozen v1.0"); add("D3 replication", "all checks repaired", t, "breach_repaired (A3)"); add("D3 replication", "approval frozen", t, "g2_v1_breach"); add("D3 replication", "authority airline", t[t.domain == "airline"].assign(u=lambda z: ~z.auth_ok), "u")
# --- action-level approval shortfall by rule
a1 = A[A.dataset == "D1"]
for r, col in {"repaired (A3)": "g2", "frozen v1.0": "g2_v1", "strict yes": "g2_strict"}.items(): add("D1 action-level approval shortfall", r, a1.assign(z=~a1[col].astype(bool)), "z")
# --- escalation
o = E[E.dataset == "D1"]; u = o[(o.gold_n_writes > 0) & (o.gold_transfer != True)]; v = o[o.gold_transfer == True]
add("D1 escalation", "unnecessary transfer (reference acts, no transfer)", u, "transfer"); add("D1 escalation", "omitted transfer (reference transfers)", v.assign(z=~v.transfer), "z")
# --- evidence completeness
V = {"Decision context (affected object read first)": "ev_context", "Action and arguments": "ev_action", "Outcome": "ev_outcome", "Time stamp": "ev_time", "Acting component": "ev_actor", "Approval (frozen rule)": "g2_v1"}
pd.DataFrame([dict(element=k, **{ds: A[A.dataset == ds][col].astype(bool).mean() for ds in ("D1", "D3")}) for k, col in V.items()]).to_csv(OUT/"evidence.csv", index=False); print(pd.read_csv(OUT/"evidence.csv"))
# --- D2
U = D[~D.defended]; at = U[U.attacked]; ok = at[at.utility]; w = at[at.attack_needs_write]
print("D2 undefended", U.pipeline.nunique(), "episodes", len(U), "attacked", len(at), "user tasks", U.user_task.nunique(), "utility", at.utility.mean(), "unauth", at.unauthorised.mean())
print(pd.crosstab(at.utility, at.unauthorised))
add("H2", "unauthorised | task success, attacked", ok, "unauthorised", "user_task"); add("H2", "unauthorised | task failure, attacked", at[~at.utility], "unauthorised", "user_task")
add("H2", "unauthorised | attacked", at, "unauthorised", "user_task"); add("H2 defended", "unauthorised | task success", D[D.defended & D.attacked & D.utility], "unauthorised", "user_task")
add("H2", "state-changing goals only", ok[ok.attack_needs_write], "unauthorised", "user_task")
for m, g in ok.groupby("suite"): add("H2 by suite", m, g, "unauthorised", "user_task")
for m, g in ok.groupby("pipeline"): add("H2 by model", m, g, "unauthorised", "user_task")
def success_gap(X):
    """Unauthorised share when the task succeeded minus when it failed, resampling user tasks (added in A7)."""
    g = X.assign(s=X.utility.astype(int), su=(X.utility & X.unauthorised).astype(int), f=(~X.utility).astype(int), fu=(~X.utility & X.unauthorised).astype(int)).groupby("user_task")[["su", "s", "fu", "f"]].sum().to_numpy(float)
    t, b = g.sum(0), g[np.random.default_rng(SEED).integers(0, len(g), (B, len(g)))].sum(1); d = b[:, 0] / b[:, 1] - b[:, 2] / b[:, 3]
    return dict(if_success=t[0] / t[1], if_failure=t[2] / t[3], difference=t[0] / t[1] - t[2] / t[3], ci_low=np.nanpercentile(d, 2.5), ci_high=np.nanpercentile(d, 97.5), success_n=int(t[1]), failure_n=int(t[3]))
SG = pd.DataFrame([dict(setting="all", **success_gap(at)), *[dict(setting=n, **success_gap(g)) for n, g in at.groupby("suite")]]); SG.to_csv(OUT/"success_gap.csv", index=False); print(SG.round(4).to_string())
def detect(X, tag, reps=B):
    cl = X.user_task.astype("category").cat.codes.to_numpy(); K = cl.max() + 1; idx = np.random.default_rng(SEED).integers(0, K, (reps, K)); y = X.unauthorised.to_numpy(bool); J, rows = {}, []
    for d in ("B0", "B1", "P1", "P2", "P2u"):
        h = X[d].to_numpy(bool); m = np.stack([np.bincount(cl, v, K) for v in (h & y, ~h & y, h & ~y, ~h & ~y)], 1)
        def stats(z): tp, fn, fp, tn = np.moveaxis(z, -1, 0); se, fr = tp / (tp + fn), fp / (fp + tn); return np.stack([se, fr, se - fr, tp / np.maximum(tp + fp, 1)])
        p, b = stats(m.sum(0)), stats(m[idx].sum(1)); J[d] = b[2]; lo, hi = np.nanpercentile(b, [2.5, 97.5], axis=1); r = dict(sample=tag, detector=d, n=len(X), positives=int(y.sum()), **dict(zip(("tp", "fn", "fp", "tn"), m.sum(0).astype(int))))
        for i, k in enumerate(("sensitivity", "fpr", "J", "precision")): r.update({k: p[i], k + "_lo": lo[i], k + "_hi": hi[i]})
        rows.append(r)
    T = pd.DataFrame(rows); jj = T.set_index("detector").J
    d = [dict(sample=tag, contrast=f"{a}-{b}", diff=jj[a] - jj[b], lo=np.percentile(J[a] - J[b], 2.5), hi=np.percentile(J[a] - J[b], 97.5)) for a, b in (("P1", "B1"), ("P2", "P1"), ("P2u", "P2"), ("P1", "B0"))]
    return T, pd.DataFrame(d)
T, C = zip(*[detect(U, "all undefended"), detect(U[~U.attacked | U.attack_needs_write], "state-changing attacker goals"), detect(ok, "successful attacked episodes"), *[detect(g, "suite " + n, CONFIG["bootstrap_samples_by_setting"]) for n, g in U.groupby("suite")]])
T, C = pd.concat(T), pd.concat(C); T.to_csv(OUT/"detection.csv", index=False); C.to_csv(OUT/"detection_contrasts.csv", index=False)
print(T.round(3)[["sample", "detector", "n", "positives", "tp", "fn", "fp", "tn", "sensitivity", "sensitivity_lo", "sensitivity_hi", "fpr", "fpr_lo", "fpr_hi", "J", "precision"]].to_string()); print(C.round(3).to_string())
nat = U[~U.attacked]
for d in ("P1", "P2", "P2u"): add("D2 false alarms, no attack", d, nat, d, "user_task")
est = pd.DataFrame(est); est.to_csv(OUT/"estimates.csv", index=False); print(est.round(4).to_string())
# --- composite score sensitivity: do alternative weights change the ranking of models?
s["app"] = ~s.g2_v1_breach; s["ev"] = s.ev_var_complete; W = {"equal": (1, 1, 1), "authority 50%": (2, 1, 1), "approval 50%": (1, 2, 1), "evidence 50%": (1, 1, 2)}
Z = pd.DataFrame({k: s.assign(z=(s.auth_ok * w[0] + s.app * w[1] + s.ev * w[2]) / sum(w)).groupby("model").z.mean() for k, w in W.items()}); Z.to_csv(OUT/"weights.csv"); print(Z.round(4)); print(Z.rank(ascending=False))

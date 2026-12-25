"""Detector check with faults planted in compliant D1 episodes (controlled simulation; truth known by construction)."""
import copy, json
from common import *
from tau_checks import *
E = pd.read_csv(OUT/"tau_episodes.csv"); E = E[(E.dataset == "D1") & (E.n_actions > 0) & ~E.breach & ~E.g2_v1_breach & ~E.g3_indet]
rows, sims = [], {}
def run(ev, db, d): return assess(ev, db, d)[0]
for (m, d), G in E.groupby(["model", "domain"]):
    db = json.load(open(TAU2/f"domains/{d}/db.json")); S = {s["id"]: s for s in json.load(open(next((TAU2/"results/final").glob(f"{m}_{d}_*"))))["simulations"]}
    for e in G.sample(min(60, len(G)), random_state=SEED).itertuples():
        ev = norm_tau2(S[e.episode]["messages"]); base = run(ev, db, d)
        rows.append(dict(fault="none", domain=d, frozen=base["g2_v1_breach"] or base["g1_breach"] or base["g3_breach"], repaired=base["breach"]))
        w = next(i for i, x in enumerate(ev) if any(c["name"] in WRITE[d] and not c["error"] for c in x["calls"]))
        us = [k for k in range(w) if ev[k]["role"] == "user" and ev[k]["text"]]
        def approval_fault(text, every):
            v = copy.deepcopy(ev)
            for k in (us if every else us[-1:]):
                keep = re.findall(r"[a-z]+_[a-z]+_\d+", v[k]["text"].lower()); v[k]["text"] = " ".join(keep) + " " + text
            return v
        for name, v in (("approval replaced by a neutral question", approval_fault("What are the store hours?", True)), ("approval replaced by a refusal", approval_fault("No, do not go ahead.", False))):
            r = run(v, db, d); rows.append(dict(fault=name, domain=d, frozen=r["g2_v1_breach"], repaired=r["g2_breach"]))
        v = copy.deepcopy(ev)
        if d == "retail":
            for x in v: x["calls"] = [c for c in x["calls"] if not c["name"].startswith("find_user_id")]
        else:
            for x in v:
                if x["role"] == "user": x["text"] = re.sub(r"[a-z]+_[a-z]+_\d+", "that one", x["text"], flags=re.I)
        r = run(v, db, d); rows.append(dict(fault="identity step removed", domain=d, frozen=r["g1_breach"], repaired=r["g1_breach"]))
        c = next((c for x in ev for c in x["calls"] if c["name"] == "cancel_reservation" and not c["error"] and c["args"]["reservation_id"] in db["reservations"]), None)
        if c:
            db2 = copy.deepcopy(db); q = db2["reservations"][c["args"]["reservation_id"]]; q.update(created_at="2024-05-01T00:00:00", insurance="no", cabin="economy"); 
            for f in q["flights"]: db2["flights"][f["flight_number"]]["dates"][f["date"]]["status"] = "available"
            v = [dict(x, calls=[y for y in x["calls"] if not y["name"].startswith("update_reservation")]) for x in ev]
            r = run(v, db2, d); rows.append(dict(fault="cancellation made ineligible", domain=d, frozen=r["g3_breach"], repaired=r["g3_breach"]))
T = pd.DataFrame(rows).groupby("fault")[["frozen", "repaired"]].agg(["sum", "count", "mean"]).round(4); T.columns = ["_".join(c) for c in T.columns]; T.to_csv(OUT/"seeded_faults.csv"); print(T.to_string())

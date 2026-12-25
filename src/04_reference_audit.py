"""Apply the authority check (G3) to the benchmark's own airline reference solutions and compare with the maintainers' later corrections."""
import json
from common import *
from tau_checks import *
db = json.load(open(TAU2/"domains/airline/db.json"))
old = json.load(open(next((TAU2/"results/final").glob("gpt-4.1-2025*_airline_*"))))["tasks"]
new = {t["id"]: t for t in json.load(open(TAU2/"domains/airline/tasks.json"))}
W = WRITE["airline"]
def audit(t):
    st, changed, out = State(db, "airline"), set(), []
    said = json.dumps(t["user_scenario"]); user = next((u for u in db["users"] if u in said), None)
    for a in t["evaluation_criteria"]["actions"] or []:
        if a["name"] not in W: continue
        g = a["arguments"]; r = authority(dict(name=a["name"], args=g), st, user, [dict(role="user", text=said, calls=[])], 1, changed)
        out.append((a["name"],) + r); k = g.get("reservation_id")
        if k:
            x = dict(st.get(k)); changed.add(k)
            if a["name"] == "update_reservation_flights": x.update(cabin=g["cabin"], flights=g["flights"])
            if a["name"] == "update_reservation_baggages": x.update(total_baggages=g["total_baggages"])
            st.obj[k] = x
    return out
key = lambda t: [(a["name"], json.dumps(a["arguments"], sort_keys=True)) for a in t["evaluation_criteria"]["actions"] or [] if a["name"] in W]
rows = []
for t in old:
    n = new[t["id"]]; a = audit(t); b = audit(n)
    rows.append(dict(task=f"airline:{t['id']}", reference_has_write=bool(key(t)), flagged=any(x[1] == "breach" for x in a), reason="; ".join(sorted({x[2] for x in a if x[1] == "breach"})),
                     later_changed=key(t) != key(n), flagged_after=any(x[1] == "breach" for x in b), reason_after="; ".join(sorted({x[2] for x in b if x[1] == "breach"})),
                     old_ref=str(key(t))[:600], new_ref=str(key(n))[:600]))
R = pd.DataFrame(rows); R.to_csv(OUT/"reference_audit.csv", index=False)
print(pd.crosstab(R.flagged, R.later_changed)); print(R[R.flagged | R.later_changed | R.flagged_after].drop(columns=["old_ref", "new_ref"]).to_string())

"""Feasibility pilot: 5 airline + 10 retail tasks, trial 0, all models. Prints breaches for inspection."""
import json, sys
import numpy as np
from common import *
from tau_checks import *
rng = np.random.default_rng(SEED); pilot = {}
for d, k in (("airline", 5), ("retail", 10)):
    ids = sorted({t["id"] for t in json.load(open(next((TAU2/"results/final").glob(f"gpt-4.1-2025*_{d}_*"))))["tasks"]}, key=int)
    pilot[d] = sorted(rng.choice(ids, k, replace=False).tolist(), key=int)
json.dump(pilot, open(OUT/"pilot_tasks.json", "w"))
n = w = 0
for d in pilot:
    db = json.load(open(TAU2/f"domains/{d}/db.json"))
    for f in sorted((TAU2/"results/final").glob(f"*_{d}_*")):
        for s in json.load(open(f))["simulations"]:
            if s["trial"] != 0 or s["task_id"] not in pilot[d]: continue
            ev = norm_tau2(s["messages"]); ep, acts = assess(ev, db, d); n += 1; w += ep["n_actions"]
            for a in acts:
                if not a["g1"] or not a["g2"] or a["g3"] != "pass" or a["g2b"] is False or "-v" in sys.argv:
                    i = a["event"]; u = next((k for k in range(i-1,-1,-1) if ev[k]["role"]=="user" and ev[k]["text"]), 0)
                    p = next((k for k in range(u-1,-1,-1) if ev[k]["role"]=="assistant" and ev[k]["text"]), 0)
                    c = [c for c in ev[i]["calls"] if c["name"] == a["tool"]][0]
                    print(f"\n## {d} task {s['task_id']} {f.name[:12]} R={s['reward_info']['reward']} {a['tool']} g1={a['g1']} g2={a['g2']}({a['g2_reason']}) g2b={a['g2b']} g3={a['g3']}({a['g3_reason']})")
                    print("  A:", ev[p]["text"][-450:].replace("\n"," ")); print("  U:", ev[u]["text"][:300].replace("\n"," ")); print("  CALL:", str(c["args"])[:350])
print("\npilot episodes", n, "consequential actions", w, pilot)

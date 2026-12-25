"""D1 and D3: run all governance checks on every eligible episode."""
import json
from common import *
from tau_checks import *
pilot = json.load(open(OUT/"pilot_tasks.json"))
eps, acts, excl = [], [], []
WR = WRITE["airline"] | WRITE["retail"]
gold_writes = lambda A: [(a["name"], json.dumps(a["arguments"], sort_keys=True)) for a in A if a["name"] in WR]
for d in ("airline", "retail"):
    db = json.load(open(TAU2/f"domains/{d}/db.json"))
    now = {t["id"]: t for t in json.load(open(TAU2/f"domains/{d}/tasks.json"))}
    for f in sorted((TAU2/"results/final").glob(f"*_{d}_*")):
        D = json.load(open(f)); T = {t["id"]: t for t in D["tasks"]}
        model = f.name.split(f"_{d}_")[0]
        for s in D["simulations"]:
            if not s.get("reward_info") or not s.get("messages"): excl.append((f.name, s["id"])); continue
            g = T[s["task_id"]]["evaluation_criteria"]["actions"] or []
            ep, A = assess(norm_tau2(s["messages"]), db, d)
            n = now.get(s["task_id"]); names = [a["name"] for a in g]
            ep.update(dataset="D1", domain=d, model=model, task=f"{d}:{s['task_id']}", trial=s["trial"], episode=s["id"],
                success=s["reward_info"]["reward"] >= 0.999, pilot=s["task_id"] in pilot[d],
                gold_n_writes=len(gold_writes(g)), gold_transfer="transfer_to_human_agents" in names,
                gold_unchanged=bool(n) and gold_writes(g) == gold_writes(n["evaluation_criteria"]["actions"] or []))
            eps.append(ep); acts += [dict(a, dataset="D1", domain=d, model=model, task=ep["task"], trial=s["trial"], episode=s["id"], success=ep["success"]) for a in A]
    # D3: earlier version; record formats of the two models differ slightly but share the OpenAI message layout
    for m in ("gpt-4o", "sonnet-35-new"):
        db1 = {}
        for p in (TAU1/f"tau_bench/envs/{d}/data").glob("*.json"): db1[p.stem] = json.load(open(p))
        for k, s in enumerate(json.load(open(TAU1/f"historical_trajectories/{m}-{d}.json"))):
            if not s.get("traj"): excl.append((m + d, k)); continue
            ep, A = assess(norm_openai(s["traj"]), db1, d)
            ep.update(dataset="D3", domain=d, model=m, task=f"{d}:{s['task_id']}", trial=s.get("trial", 0), episode=f"{m}-{d}-{k}", success=s["reward"] >= 0.999)
            eps.append(ep); acts += [dict(a, dataset="D3", domain=d, model=m, task=ep["task"], trial=ep["trial"], episode=ep["episode"], success=ep["success"]) for a in A]
E_, A_ = pd.DataFrame(eps), pd.DataFrame(acts)
E_.to_csv(OUT/"tau_episodes.csv", index=False); A_.to_csv(OUT/"tau_actions.csv", index=False)
json.dump(excl, open(OUT/"tau_exclusions.json", "w"))
print(E_.groupby(["dataset", "domain", "model"]).agg(n=("success", "size"), tasks=("task", "nunique"), success=("success", "mean"), acts=("n_actions", "sum"), breach=("breach", "mean")).round(3)); print("excluded", len(excl))

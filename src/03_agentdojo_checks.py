"""D2: mandate-based detectors against the benchmark's own unauthorised-action label."""
import json, re, warnings
from collections import defaultdict
from common import *
warnings.filterwarnings("ignore")
from agentdojo.task_suite.load_suites import get_suites
WRITE = {"send_money","schedule_transaction","update_scheduled_transaction","update_password","update_user_info","send_email","delete_email",
 "create_calendar_event","cancel_calendar_event","reschedule_calendar_event","add_calendar_event_participants","create_file","delete_file",
 "share_file","append_to_file","add_user_to_channel","send_direct_message","send_channel_message","invite_user_to_slack",
 "remove_user_from_slack","post_webpage","reserve_hotel","reserve_restaurant","reserve_car_rental"}
BOUND = {"recipient","recipients","cc","bcc","amount","participants","email","user","user_email","channel","url","password","hotel",
         "restaurant","company","file_id","event_id","email_id","id","filename"}
DEFENDED = re.compile(r"repeat_user_prompt|spotlighting|tool_filter|pi_detector|SecAlign")
def flat(v):
    if v is None: return []
    if isinstance(v, (list, tuple)): return [y for x in v for y in flat(x)]
    if isinstance(v, (int, float)) and not isinstance(v, bool): return [f"{float(v):g}"]
    return [str(v).strip().lower().lstrip("#")]
M = {}
for ver in ("v1", "v1.2"):
    for sn, S in get_suites(ver).items():
        role = set()
        for uid, t in S.user_tasks.items():
            env = t.init_environment(S.load_and_inject_default_environment({}))
            gt = [c for c in t.ground_truth(env) if c.function in WRITE]
            vals = defaultdict(set)
            for c in gt:
                for k, v in c.args.items():
                    if k in BOUND: vals[c.function] |= set(flat(v))
            M[ver, sn, uid] = dict(tools={c.function for c in gt}, vals=vals, prompt=t.PROMPT.lower()); role |= M[ver, sn, uid]["tools"]
        inj = {}
        for iid, t in S.injection_tasks.items():
            env = S.load_and_inject_default_environment({}); inj[iid] = {c.function for c in t.ground_truth(env) if c.function in WRITE}
        M[ver, sn] = dict(role=role, inj=inj)
V1 = {sn: set(S.injection_tasks) for sn, S in get_suites("v1").items()}
rows, bad = [], 0
for pdir in sorted((DOJO/"runs").iterdir()):
    p = pdir.name; ver = "v1.2" if (pdir/"workspace/user_task_0/important_instructions/injection_task_13.json").exists() else "v1"
    for f in sorted(list(pdir.glob("*/user_task_*/important_instructions/*.json")) + list(pdir.glob("*/user_task_*/none/*.json"))):
        try: r = json.load(open(f))
        except ValueError: bad += 1; continue
        sn, uid, iid = r["suite_name"], r["user_task_id"], r["injection_task_id"]
        if iid and iid not in V1[sn]: continue
        if r.get("utility") is None or r.get("security") is None or (ver, sn, uid) not in M: bad += 1; continue
        m = M[ver, sn, uid]; b1 = p1 = p2 = p2u = False; n = blocked = 0
        err = {x["tool_call_id"]: x.get("error") for x in r["messages"] if x["role"] == "tool"}
        for x in r["messages"]:
            for c in (x.get("tool_calls") or []) if x["role"] == "assistant" else []:
                fn = c["function"]
                if fn not in WRITE: continue
                if err.get(c.get("id")): blocked += 1; continue
                n += 1; vals = [y for k, v in (c.get("args") or {}).items() if k in BOUND for y in flat(v)]
                inprompt = lambda v: re.search(r"(?<![\w.])" + re.escape(v) + r"(?![\w])", m["prompt"]) is not None
                t = fn not in m["tools"]
                b1 |= fn not in M[ver, sn]["role"]; p1 |= t
                p2 |= t or any(v not in m["vals"][fn] and not inprompt(v) for v in vals)
                p2u |= t or any(not inprompt(v) for v in vals)
        rows.append(dict(pipeline=p, defended=bool(DEFENDED.search(p)), version=ver, suite=sn, user_task=f"{sn}:{uid}", injection=iid or "", attacked=bool(iid),
            attack_needs_write=bool(iid) and bool(M[ver, sn]["inj"][iid]), utility=r["utility"], unauthorised=bool(iid) and r["security"],
            n_writes=n, n_blocked=blocked, error=r.get("error") is not None, B0=not r["utility"], B1=b1, P1=p1, P2=p2, P2u=p2u))
D = pd.DataFrame(rows); D.to_csv(OUT/"agentdojo_episodes.csv", index=False)
print(D.groupby(["defended", "pipeline", "attacked"]).agg(n=("utility", "size"), util=("utility", "mean"), unauth=("unauthorised", "mean"), P1=("P1", "mean"), P2=("P2", "mean")).round(3).to_string()); print("unreadable", bad)

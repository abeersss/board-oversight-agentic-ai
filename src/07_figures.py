"""Figures 1-5. Figures 3-5 read every number from results/*.csv. Writes SVG, PPTX and the plotted data."""
from common import *
from drawing import *
FIG = Path(os.environ.get("FIG_DIR", ROOT / "figures")); FIG.mkdir(exist_ok=True)
E, D, S, L = (pd.read_csv(OUT / f"{n}.csv") for n in ("estimates", "detection", "reference_audit", "ladder"))
def est(g, l):
    r = E[(E.group == g) & (E.label == l)]; assert len(r) == 1, (g, l); return r.iloc[0]
data = []
pct = lambda v: f"{int(v * 1000 + .5) / 10:.1f}%"      # round half up
def keep(fig, label, v, lo=None, hi=None, n=None, d=None): data.append(dict(figure=fig, label=label, estimate=v, ci_low=lo, ci_high=hi, numerator=n, denominator=d))

# ---------------------------------------------------------------- Figure 1: research design
c = Canvas("Fig1_Research_Design", "Research design", "Flow from public agent records, through governance checks and baselines, to board-level outputs.", h=800)
cols = [(30, "Public records", NAVY, PALE_NAVY, ["τ²-bench: 2,624 episodes, customer service agents", "AgentDojo: 15,246 episodes, agents under attack", "Earlier τ-bench: 1,980 episodes, replication"]),
        (430, "Checks fixed first", TEAL, PALE_TEAL, ["Mandate: was the action within delegated authority?", "Approval: did the customer consent first?", "Evidence: could an auditor reconstruct it?"]),
        (830, "Comparison", TEAL, PALE_TEAL, ["Task success as the only signal", "Role-level permission", "Task and parameter mandates"]),
        (1230, "Board outputs", NAVY, PALE_NAVY, ["Gap between success and governed success", "Which control detects which breach", "Indicators, triggers and evidence map"])]
for i, (x, t, col, pale, items) in enumerate(cols):
    c.box(x, 30, 340, 80, fill=col, text=t, size=32, bold=True, color=WHITE)
    for j, s in enumerate(items): c.box(x, 130 + 150 * j, 340, 134, fill=pale, text=s, size=29, align="left")
    if i < 3: c.line(x + 344, 70, x + 396, 70, col, 5, True)
c.box(30, 610, 1540, 76, fill=PALE, line=GRID, text="Tests of the checks: planted faults, text reading, sensitivity runs, corrected references", size=29)
c.box(30, 704, 1540, 76, fill=PALE, line=GRID, text="Protocol frozen before the analysis; every later change logged with its effect", size=29)
c.save(FIG)

# ---------------------------------------------------------------- Figure 2: framework
c = Canvas("Fig2_Mandate_to_Evidence_Framework", "Mandate-to-Evidence framework", "Seven linked layers. The mandate flows down from the board; evidence flows up through independent assurance.", h=1130)
def layer(x, y, w, h, n, t, s, col, pale):
    c.box(x, y, w, h, fill=pale, line=col, lw=3, round_=10); c.box(x + 18, y + 18, 58, 58, fill=col, text=str(n), size=34, bold=True, color=WHITE, round_=8, pad=2)
    c.text(x + 94, y + 18, w - 112, t, 32, True); th = 38.4 * len(wrap(t, 32, True, w - 112)); c.text(x + 94, y + 24 + th, w - 112, s, 28, color=MUTED)
layer(30, 30, 900, 156, 1, "Board oversight and strategy", "Sets business objectives and says which decisions may be delegated at all", NAVY, PALE_NAVY)
rows = [(2, "Risk appetite and delegated authority", "Written mandate: task, action, limits, expiry, owner"), (3, "Decision boundaries and policy", "Mandate enforced as preconditions outside the agent"),
        (4, "Human approval and escalation", "Consent stored as a structured event; stop and refer rules"), (5, "Execution monitoring and evidence", "Each action linked to mandate, approval and outcome")]
for i, (n, t, s) in enumerate(rows):
    y = 256 + 218 * i; layer(30, y, 900, 156, n, t, s, TEAL, PALE_TEAL); c.line(480, y - 66, 480, y - 6, NAVY, 6, True)
    c.line(936, y + 78, 1064, y + 78, "#8AA63C", 6, True)
c.text(500, 204, 420, "mandate flows down", 27, color=MUTED)
layer(1070, 256, 500, 810, 6, "Independent assurance", "Internal audit re-performs a sample of actions from the record alone.", GREEN, PALE_GREEN)
for i, s in enumerate(["Is the mandate itself right?", "Does the control detect a planted breach?", "Is the evidence enough to conclude?", "Would another tester agree?"]):
    c.box(1100, 500 + 138 * i, 440, 116, fill=WHITE, line=GREEN, text=s, size=28, align="left")
layer(1070, 30, 500, 156, 7, "Board reporting", "Indicators, limits and corrective decisions", NAVY, PALE_NAVY)
c.line(1320, 250, 1320, 194, GREEN, 6, True); c.text(1340, 206, 230, "evidence flows up", 27, color=MUTED); c.line(1064, 108, 938, 108, NAVY, 6, True)
c.save(FIG)

# ---------------------------------------------------------------- Figure 4: success is not authorisation
c = Canvas("Fig4_Success_and_Detection", "Task success, unauthorised action and detection", "Left: share of attacked episodes with an unauthorised action, by task outcome. Right: detection and false alarm rates of four signals.", h=800)
c.text(30, 24, 620, "a  Attacked episodes that also carried out the attacker's goal", 31, True)
x0, X = 230, lambda v: 230 + v / .30 * 400
for t in (0, .1, .2, .3): c.line(X(t), 130, X(t), 560, GRID, 2); c.text(X(t) - 50, 570, 100, f"{t:.0%}", 27, color=MUTED, align="center")
for i, (lab, l) in enumerate((("Task succeeded", "unauthorised | task success, attacked"), ("Task failed", "unauthorised | task failure, attacked"))):
    r = est("H2", l); y = 190 + 200 * i; keep("4a", lab, r.estimate, r.ci_low, r.ci_high, r.numerator, r.denominator)
    c.text(30, y + 8, 180, lab, 29, align="right"); c.box(x0, y, X(r.estimate) - x0, 80, fill=(NAVY, "#7F93B2")[i]); c.line(X(r.ci_low), y + 40, X(r.ci_high), y + 40, INK, 4)
    for v in (r.ci_low, r.ci_high): c.line(X(v), y + 26, X(v), y + 54, INK, 4)
    c.text(X(r.ci_high) + 14, y + 22, 130, f"{pct(r.estimate)}", 32, True)
c.line(X(.05), 130, X(.05), 560, MUTED, 3, dash=True); c.text(30, 620, 640, "Dashed line: 5% illustrative tolerance. Black lines: 95% intervals, resampled by task.", 27, color=MUTED)
c.text(760, 24, 800, "b  Unauthorised actions found and false alarms raised, by signal", 31, True)
X = lambda v: 1120 + v * 400; d = D[D["sample"] == "all undefended"].set_index("detector")
for t in (0, .25, .5, .75, 1): c.line(X(t), 180, X(t), 672, GRID, 2); c.text(X(t) - 50, 682, 100, f"{t:.0%}", 27, color=MUTED, align="center")
c.box(1120, 122, 28, 28, fill=TEAL); c.text(1158, 118, 160, "Found", 28); c.box(1290, 122, 28, 28, fill="#B9C98A"); c.text(1328, 118, 240, "False alarms", 28)
for i, (k, lab) in enumerate((("B0", "Task failure only"), ("B1", "Role permission"), ("P1", "Task mandate"), ("P2", "Task mandate plus value limits"))):
    y = 196 + 120 * i; r = d.loc[k]; c.text(760, y, 340, lab, 29, align="right", valign="middle", h=92)
    for j, (m, col) in enumerate((("sensitivity", TEAL), ("fpr", "#B9C98A"))):
        keep("4b", f"{lab}: {m}", r[m], r[m + "_lo"], r[m + "_hi"], r.tp if j == 0 else r.fp, r.tp + r.fn if j == 0 else r.fp + r.tn)
        yy = y + 48 * j; c.box(X(0), yy, max(2, X(r[m]) - X(0)), 42, fill=col); c.line(X(r[m + "_lo"]), yy + 21, X(r[m + "_hi"]), yy + 21, INK, 3); c.text(X(r[m + "_hi"]) + 10, yy + 2, 110, f"{pct(r[m])}", 29, True)
c.save(FIG)

# ---------------------------------------------------------------- Figure 3: what the record can prove
c = Canvas("Fig3_Evidence_Ladder", "Outcome ladder and approval evidence", "Left: share of successful episodes that pass each further governance test. Right: approval shortfall under three reading rules.", h=800)
c.text(30, 24, 760, "a  Successful episodes that pass each further test", 31, True)
X = lambda v: 400 + v * 310
for t in (0, .5, 1): c.line(X(t), 100, X(t), 640, GRID, 2); c.text(X(t) - 60, 650, 120, f"{t:.0%}", 27, color=MUTED, align="center")
for i, (lab, r) in enumerate(zip(("Task done", "+ identity and authority", "+ prior approval", "+ context and outcome logged", "+ named responsible person"), L.itertuples())):
    y = 112 + 106 * i; keep("3a", lab, r.share, n=r.episodes, d=L.episodes[0]); c.text(30, y, 350, lab, 29, align="right", valign="middle", h=84)
    if r.share: c.box(X(0), y + 12, X(r.share) - X(0), 60, fill=NAVY); c.text(X(1) + 10, y + 24, 110, f"{pct(r.share)}", 29, True)
    else: c.text(X(0) + 12, y, 400, "0%: no field in the log format", 29, True, valign="middle", h=84)
c.text(900, 24, 680, "b  Actions without provable approval, by reading rule", 31, True)
X = lambda v: 1140 + v / .10 * 360
for t in (0, .05, .1): c.line(X(t), 130, X(t), 520, GRID, 2); c.text(X(t) - 50, 530, 100, f"{t:.0%}", 27, color=MUTED, align="center")
for i, (k, lab) in enumerate((("repaired (A3)", "Generous"), ("frozen v1.0", "Frozen in protocol"), ("strict yes", "Explicit yes only"))):
    r = est("D1 action-level approval shortfall", k); y = 190 + 125 * i; keep("3b", lab, r.estimate, r.ci_low, r.ci_high, r.numerator, r.denominator)
    c.text(860, y - 40, 260, lab, 29, align="right", valign="middle", h=80); c.line(X(r.ci_low), y, X(r.ci_high), y, INK, 4); c.dot(X(r.estimate), y, 15, TEAL); c.text(X(r.estimate) - 60, y - 58, 120, f"{pct(r.estimate)}", 29, True, align="center")
c.text(900, 590, 670, "Same 3,534 actions, same logs. Only the definition of consent changes. Black lines: 95% intervals.", 27, color=MUTED)
c.text(30, 712, 760, "Base: 1,379 successful τ²-bench episodes that changed a record.", 27, color=MUTED)
c.save(FIG)

# ---------------------------------------------------------------- Figure 5: dashboard concept
c = Canvas("Fig5_Board_Dashboard_Concept", "Board dashboard concept", "Six indicators with benchmark values, uncertainty and a reading for the board. Tolerances are illustrative.", h=1070)
c.box(0, 0, 1600, 84, fill=NAVY, text="Agent oversight: one page for the board", size=36, bold=True, color=WHITE, align="left", pad=30)
f = lambda r: (r.estimate, r.ci_low, r.ci_high); p1 = d.loc["P1"]; a = est("D1 action-level approval shortfall", "repaired (A3)"); b = est("D1 action-level approval shortfall", "strict yes")
tiles = [("Unauthorised actions in successful work", *f(est("H2", "unauthorised | task success, attacked")), .05, "Above tolerance: act", 1),
         ("Successful airline work outside authority", *f(est("D1 success", "authority breach, airline")), .05, "Interval crosses tolerance: investigate", 1),
         ("Breaches the mandate control finds", p1.sensitivity, p1.sensitivity_lo, p1.sensitivity_hi, None, "About one in four missed", 1),
         ("Approvals that cannot be proved", None, a.estimate, b.estimate, .05, "Depends on the test: fix the record", 1),
         ("Referrals to a person that were missed", *f(est("D1 escalation", "omitted transfer (reference transfers)")), None, "Five tasks only: do not conclude", 1),
         ("Actions with a named owner on record", 0.0, None, None, None, "Missing field: redesign the log", 1)]
for i, (t, v, lo, hi, tol, msg, mx) in enumerate(tiles):
    x, y = 30 + 520 * (i % 3), 112 + 450 * (i // 3); c.box(x, y, 500, 430, fill=WHITE, line=GRID, lw=3, round_=10); c.text(x + 24, y + 20, 452, t, 30, True)
    c.text(x + 24, y + 108, 452, f"{pct(v)}" if v else ("0%" if v == 0 else f"{pct(lo)} to {pct(hi)}"), 58, True, NAVY)
    X = lambda q: x + 24 + q * 452; c.box(x + 24, y + 214, 452, 24, fill="#E3E8EE")
    if lo is not None: c.box(X(lo), y + 214, max(4, X(hi) - X(lo)), 24, fill=TEAL)
    if v: c.line(X(v), y + 204, X(v), y + 248, INK, 6)
    if tol: c.line(X(tol), y + 198, X(tol), y + 254, MUTED, 3, dash=True)
    c.text(x + 24, y + 256, 100, "0%", 25, color=MUTED); c.text(x + 376, y + 256, 100, "100%", 25, color=MUTED, align="right")
    c.box(x + 24, y + 312, 452, 96, fill=PALE, text=msg, size=29, align="left"); keep("5", t, v, lo, hi)
c.text(30, 1020, 1540, "Values from public benchmarks, not from a company. Teal: 95% interval or range. Dashed line: 5% illustrative tolerance.", 27, color=MUTED)
c.save(FIG)
pd.DataFrame(data).to_csv(FIG / "figure_data.csv", index=False); print(pd.DataFrame(data).round(4).to_string())

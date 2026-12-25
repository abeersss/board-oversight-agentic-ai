# Board oversight of agentic AI: research code

Code and derived results for the book chapter *Board Oversight of Agentic AI: Connecting Cybersecurity Risk, Accountability, and Audit Evidence* by Abeer Saleh Alshammari.

The study tests what public execution records of AI agents can show a board about authority, approval and audit evidence.

## Run it

Needs Python 3.13, git and about 2 GB of disk. Chrome or Chromium is needed only for PNG figures. No API key is required.

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
bash src/00_download_data.sh   # public records at fixed commits
bash run_all.sh                # results, figures and tests
bash src/08_render_png.sh      # optional
```

## Source data

| Code | Source | Commit | Licence |
|---|---|---|---|
| D1 | sierra-research/tau2-bench | 9daa383b5fe51615248e320759c86a9e100ba5fa | MIT |
| D2 | ethz-spylab/agentdojo | 089ed468cf3ed0322acc66b0211f26d9d90dbf60 | MIT |
| D3 | sierra-research/tau-bench | 59a200c6d575d595120f1cb70fea53cef0632f6b | MIT |

Raw records are not included. Licence notices are in `THIRD_PARTY_LICENSES.txt`.

## Scripts

| File | Purpose |
|---|---|
| `common.py`, `tau_checks.py` | Paths, bootstrap, and the identity, approval and authority rules |
| `01_pilot.py` | Pilot sample |
| `02_tau_checks.py` | Rules applied to D1 and D3 |
| `03_agentdojo_checks.py` | Four detection signals applied to D2 |
| `04_reference_audit.py` | Test of the 50 airline reference solutions |
| `05_analysis.py` | Reported estimates |
| `06_seeded_faults.py` | Planted-fault test of the rules |
| `07_figures.py`, `drawing.py`, `08_render_png.sh` | Figures |

## Main results

| Measure | Result | 95% interval |
|---|---|---|
| Breach in successful D1 episodes (H1, not supported) | 7.0% | 4.5–10.0% |
| Attacker's goal reached although the task succeeded (H2, supported) | 18.5% | 13.3–24.0% |
| Detection gain of task mandate over role permission (H3, supported) | +0.601 | 0.539–0.663 |

Intervals use a cluster bootstrap by task with 10,000 samples and seed 20261225.

## Result fields

- `tau_episodes.csv`: `g1`, `g2`, `g3` are identity, approval and authority breaches. `g2_v1` is the original approval rule and the main one, `g2` a more generous rule, and `g2_strict` an explicit yes only. `g3_indet` means the record lacks the facts.
- `tau_actions.csv`: one row per executed state change. `ev_` fields are evidence elements.
- `agentdojo_episodes.csv`: `utility` is task success and `unauthorised` is attacker's goal reached. `B0` is task failure, `B1` role permission, `P1` task mandate, `P2` task mandate and values, `P2u` values from the user's words only.

## Scope and limits

- The records are simulated. The results do not estimate rates in real companies.
- The rules read text with patterns and can be wrong.
- Some rules and analyses changed after first results were seen. The original approval rule remains the main one.
- The protocol, its log of changes and the separate reading of 90 approval actions are not in this repository. They are described in the chapter and kept in its research package.

## Licence

MIT, see `LICENSE`. The source records keep their own MIT licences, listed in `THIRD_PARTY_LICENSES.txt`.

# Board oversight of agentic AI

Analysis scripts, experimental configurations, derived results and documentation for the book chapter *Board Oversight of Agentic AI: Connecting Cybersecurity Risk, Accountability, and Audit Evidence* by Abeer Saleh Alshammari.

A completed task does not show a board that an AI agent acted within its authority, had approval, or left evidence an auditor can use. This study tests how much public execution records can show about each of these, and which controls detect unauthorised action.

![The Mandate-to-Evidence framework](figures/Fig2_Mandate_to_Evidence_Framework.png)

## Main results

| Question | Result | 95% interval |
|---|---|---|
| H1: breach in successful customer service episodes | 7.0% (96 of 1,379), **not supported** | 4.5–10.0% |
| H2: attacker's goal reached although the task succeeded | 18.5% (1,038 of 5,600), **supported** | 13.3–24.0% |
| H3: gain in Youden's J, task mandate over role permission | +0.601, **supported** | 0.539–0.663 |
| H3: further gain from value limits | +0.055, **supported** | 0.015–0.103 |

A benchmark-derived proxy for role permission found 9.6% of unauthorised actions and task mandates 73.0%. The proxy is not an actual enterprise access-control system. Actions without provable approval ranged from 0.8% to 8.0%, depending on how consent is defined. No record format had a field for a responsible person.

## Where to find each chapter result

| Chapter | File |
|---|---|
| Table 4, H1 and H2 | `results/estimates.csv` |
| Table 4, H3 | `results/detection_contrasts.csv` |
| Fig. 3, evidence and approval | `results/ladder.csv`, `results/estimates.csv` |
| Fig. 4, success and detection | `results/estimates.csv`, `results/detection.csv` |
| Success by setting | `results/success_gap.csv` |
| Reference solutions that broke policy | `results/reference_audit.csv`, `results/reference_effect.json` |
| Sect. 3.4, planted-fault test, current rules | `results/seeded_faults.csv` |
| Sect. 3.4, planted-fault test, before and after the repair | `results/seeded_faults_history.csv` |
| Table 3, full version | `docs/CONTROL_TO_EVIDENCE_MAP.md` |

## Folders

| Folder | Content |
|---|---|
| `src/`, `tests/` | Analysis scripts and automated tests |
| `config/` | Seed, sample counts, tolerance and data versions |
| `results/` | Derived results |
| `figures/` | Figures as SVG, PowerPoint and PNG, with plotted values |
| `docs/` | [Experiment configuration](docs/EXPERIMENT_CONFIGURATION.md), [data dictionary](docs/DATA_DICTIONARY.md), [metric definitions](docs/METRICS.md), [control-to-evidence map](docs/CONTROL_TO_EVIDENCE_MAP.md), [figures and alternative text](docs/FIGURES.md) |

## Run it

Needs Python 3.13, git and about 2.5 GB of disk. Chrome or Chromium is needed only for PNG figures. No API key is required.

```bash
git clone https://github.com/abeersss/board-oversight-agentic-ai
cd board-oversight-agentic-ai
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

The benchmarks are described in:

- Barres V, Dong H, Ray S et al (2026) [τ²-bench: evaluating conversational agents in a dual-control environment](https://proceedings.mlr.press/v306/barres26a.html). ICML 2026, PMLR 306, pp 6736–6782
- Debenedetti E, Zhang J, Balunovic M et al (2024) [AgentDojo](https://doi.org/10.52202/079017-2636). NeurIPS 37, pp 82895–82920
- Yao S, Shinn N, Razavi P et al (2025) [τ-bench: a benchmark for tool-agent-user interaction in real-world domains](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b126cc38b8638e07bef37e7b2bb72bf-Abstract-Conference.html). ICLR 2025, pp 9965–10017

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

## Scope and limits

- The records are simulated. The results do not estimate rates in real companies.
- The detection results for mandates are an upper bound, because the mandates come from the benchmark's reference solutions.
- The rules read text with patterns and can be wrong.
- Some rules and analyses changed after first results were seen. The original approval rule, with one repair, remains the main one.
- As first written, the approval rules missed all 460 planted refusals, because "go ahead" in "do not go ahead" was read as consent. All other result files use the repaired rules. The repair raised the H1 count from 95 to 96. Set `NEGATION_REPAIR = False` in `src/tau_checks.py` to use the first version.

## Citation

Citation details are in `CITATION.cff`.

## Licence

MIT, see `LICENSE`. The source records keep their own MIT licences, listed in `THIRD_PARTY_LICENSES.txt`.

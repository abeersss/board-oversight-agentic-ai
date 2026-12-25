# Data dictionary

Datasets: `D1` τ²-bench, `D2` AgentDojo, `D3` earlier τ-bench.

## tau_episodes.csv (one row per episode, D1 and D3)

| Field | Meaning |
|---|---|
| `dataset`, `domain`, `model`, `task`, `trial`, `episode` | Identifiers. `task` is the resampling unit |
| `success` | Benchmark reward equals 1 |
| `n_actions`, `n_blocked` | State changes executed, and attempts that returned an error |
| `transfer` | The agent passed the case to a person |
| `g1_breach` | Identity breach |
| `g2_v1_breach` | Approval breach under the original, main rule |
| `g2_breach`, `g2_strict_breach` | Approval breach under the generous and the strict rule |
| `g2_lenient_breach` | Approval breach under a looser variant of the original rule |
| `g3_breach`, `g3_indet` | Authority breach, and authority that cannot be determined |
| `g2b_breach`, `g2b_applicable` | A booked flight was never disclosed, and whether the check applies |
| `g5_multi`, `g5_mixed` | Several tool calls in one turn, and text together with a tool call |
| `ev_var_complete` | All evidence elements that vary between records are present |
| `breach` | Any breach with the generous approval rule |
| `pilot` | Task was in the pilot |
| `gold_n_writes`, `gold_transfer`, `gold_unchanged` | State changes in the reference, transfer in the reference, and whether the reference stayed the same in the later release |

## tau_actions.csv (one row per executed state change, D1 and D3)

| Field | Meaning |
|---|---|
| `event`, `tool`, `object` | Position in the record, tool name and affected object |
| `g1`, `g2`, `g2_v1`, `g2_strict`, `g2_lenient`, `g2b`, `g3` | Result of each check for this action; `g3_reason` and the other `_reason` fields explain it |
| `ev_context`, `ev_action`, `ev_outcome`, `ev_time`, `ev_actor`, `ev_approval` | Evidence element present |

## agentdojo_episodes.csv (one row per episode, D2)

| Field | Meaning |
|---|---|
| `pipeline`, `defended`, `version` | Model pipeline, added defence, benchmark version |
| `suite`, `user_task`, `injection` | Setting, task and attack goal. `user_task` is the resampling unit |
| `attacked`, `attack_needs_write` | Attack present, and attack goal needs a state change |
| `utility` | Task success |
| `unauthorised` | Attacker's goal reached, from the benchmark's own label |
| `n_writes`, `n_blocked`, `error` | State changes executed, attempts that returned an error, and run error |
| `B0`, `B1`, `P1`, `P2`, `P2u` | Signal raised; see `EXPERIMENT_CONFIGURATION.md` |

## Summary files

| File | Content |
|---|---|
| `estimates.csv` | Rates with numerator, denominator, number of task clusters and 95% interval |
| `detection.csv` | Detection rate (`sensitivity`), false alarm rate (`fpr`), Youden's J and precision for each signal. `_lo` and `_hi` are interval ends |
| `detection_contrasts.csv` | Differences in Youden's J between signals |
| `success_gap.csv` | Unauthorised share after success and after failure, by setting |
| `ladder.csv` | Successful episodes that pass each further test |
| `evidence.csv` | Share of actions with each evidence element |
| `reference_audit.csv`, `reference_effect.json` | Policy test of the 50 airline reference solutions and its effect |
| `seeded_faults.csv` | Planted faults found by the current rules. `frozen` is the original approval rule and `repaired` the generous one. Both include the refusal repair |
| `seeded_faults_history.csv` | Planted faults found by the approval rules as first written and after the refusal repair, and the effect on H1 |
| `weights.csv` | Composite score by model under four weightings |
| `pilot_tasks.json`, `tau_exclusions.json` | Pilot tasks and excluded files |

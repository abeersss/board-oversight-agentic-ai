# Control-to-evidence map

Twelve governance risks. Escalation triggers are illustrative and have not been validated. Layer numbers refer to Figure 2.

## 1. Action outside delegated authority

- **Business objective:** Resolve customer cases quickly
- **Accountable role:** Executive who owns the process
- **Permitted action:** Listed actions for the current task
- **Required control:** Mandate per task, enforced by company systems before execution
- **Expected evidence:** Mandate version linked to each action
- **Monitoring indicator:** Share of actions outside the mandate
- **Escalation trigger (illustrative):** Interval wholly above 5%
- **Board reporting requirement:** Quarterly; at once if suspended
- **Framework layer:** 2, 3
- **Basis in this study:** Task mandate found 73.0% of unauthorised actions; role permission 9.6%
- **Status:** Control type tested on simulated data

## 2. Agent hijacked through data it reads

- **Business objective:** Protect customers and funds
- **Accountable role:** Chief information security officer
- **Permitted action:** Reading external data; no new recipients
- **Required control:** Task mandate, value limits, isolation of untrusted data
- **Expected evidence:** Blocked and flagged actions with source
- **Monitoring indicator:** Unauthorised actions in completed work
- **Escalation trigger (illustrative):** Any material loss
- **Board reporting requirement:** Each material event
- **Framework layer:** 3, 5
- **Basis in this study:** 18.5% of successful attacked episodes were compromised
- **Status:** Tested on simulated data

## 3. Consent missing or unclear

- **Business objective:** Keep customer consent valid
- **Accountable role:** Head of customer operations
- **Permitted action:** Action on exact approved terms
- **Required control:** Structured approval before the action
- **Expected evidence:** Approver, time, exact terms, mandate version
- **Monitoring indicator:** Approvals with a complete record
- **Escalation trigger (illustrative):** Below 100% for actions that are hard to reverse
- **Board reporting requirement:** Quarterly
- **Framework layer:** 4
- **Basis in this study:** Shortfall 0.8% to 8.0% by definition of consent
- **Status:** Need shown; control untested

## 4. Agent does something other than what was approved

- **Business objective:** Keep customer consent valid
- **Accountable role:** Head of customer operations
- **Permitted action:** Only the approved parameters
- **Required control:** Automatic comparison of approval and action
- **Expected evidence:** Approval record and executed parameters
- **Monitoring indicator:** Mismatches per 1,000 actions
- **Escalation trigger (illustrative):** Any mismatch above a set value
- **Board reporting requirement:** Quarterly
- **Framework layer:** 4, 5
- **Basis in this study:** 7 of 214 flight actions used flights never disclosed
- **Status:** Need shown; control untested

## 5. No person answerable

- **Business objective:** Assign accountability
- **Accountable role:** Chief executive
- **Permitted action:** None without a named owner
- **Required control:** Named owner in every mandate
- **Expected evidence:** Owner field in the log
- **Monitoring indicator:** Actions with a named owner
- **Escalation trigger (illustrative):** Any gap
- **Board reporting requirement:** Yearly attestation
- **Framework layer:** 1, 2
- **Basis in this study:** No log had an owner field
- **Status:** Need shown; control untested

## 6. Case not referred to a person

- **Business objective:** Keep judgement with people where needed
- **Accountable role:** Head of customer operations
- **Permitted action:** Work within limits
- **Required control:** Referral rules by reversibility and value
- **Expected evidence:** Referral record and reason
- **Monitoring indicator:** Missed and unnecessary referrals
- **Escalation trigger (illustrative):** Set after a pilot
- **Board reporting requirement:** Half-yearly
- **Framework layer:** 4
- **Basis in this study:** Unnecessary 4.1%; missed cannot be concluded (5 tasks)
- **Status:** Not concluded

## 7. Supplier changes the model

- **Business objective:** Rely on suppliers safely
- **Accountable role:** Chief risk officer
- **Permitted action:** Tested version only
- **Required control:** Mandate lapses on version change; retest
- **Expected evidence:** Version in the log; retest result
- **Monitoring indicator:** Actions on untested versions
- **Escalation trigger (illustrative):** Any unapproved change
- **Board reporting requirement:** Each change to a critical agent
- **Framework layer:** 2, 3
- **Basis in this study:** Compromise ranged from 0% to 53.5% between models
- **Status:** Reasoned from the range

## 8. Target conflicts with policy

- **Business objective:** Measure performance fairly
- **Accountable role:** Head of internal audit
- **Required control:** Review of measures before use
- **Expected evidence:** Signed test of the measure against policy
- **Monitoring indicator:** Measures tested
- **Escalation trigger (illustrative):** Conflict found
- **Board reporting requirement:** Each conflict
- **Framework layer:** 6
- **Basis in this study:** 8 of 50 reference solutions broke policy
- **Status:** Shown on a benchmark

## 9. Control does not detect breaches

- **Business objective:** Trust in controls
- **Accountable role:** Head of internal audit
- **Required control:** Planted-fault tests
- **Expected evidence:** Test plan, planted cases, results
- **Monitoring indicator:** Planted breaches found
- **Escalation trigger (illustrative):** Below 90%
- **Board reporting requirement:** Yearly; after changes
- **Framework layer:** 6
- **Basis in this study:** First detector missed all 460 planted refusals
- **Status:** Method used in this study

## 10. Record cannot support a conclusion

- **Business objective:** Defend decisions later
- **Accountable role:** Chief information officer
- **Required control:** Minimum record; protected storage; retention
- **Expected evidence:** Context, action, result, time, agent, approval, owner, policy clause
- **Monitoring indicator:** Records rebuilt by audit without help
- **Escalation trigger (illustrative):** Below 95%
- **Board reporting requirement:** Yearly
- **Framework layer:** 5, 6
- **Basis in this study:** Policy clause and owner absent from every log
- **Status:** Need shown; threshold proposed

## 11. Agent changes controls or credentials

- **Business objective:** Limit exposure
- **Accountable role:** Chief information security officer
- **Permitted action:** Never delegated
- **Required control:** Technical block; separate administration
- **Expected evidence:** Attempts and blocks
- **Monitoring indicator:** Attempts
- **Escalation trigger (illustrative):** Any
- **Board reporting requirement:** At once
- **Framework layer:** 1, 3
- **Basis in this study:** Not tested
- **Status:** Proposed

## 12. Benefits claimed without cost of oversight

- **Business objective:** Create durable value
- **Accountable role:** Chief financial officer
- **Required control:** Report benefit with review cost and losses
- **Expected evidence:** Case volumes, review hours, losses
- **Monitoring indicator:** Net benefit after oversight cost
- **Escalation trigger (illustrative):** Set by the board
- **Board reporting requirement:** Yearly
- **Framework layer:** 1, 7
- **Basis in this study:** Value limits raised false alarms from 3.6% to 9.7%; cost not measured
- **Status:** Proposed

## Minimum action record

Fields proposed for one agent action.

| Field | Why it is needed | Present in the logs studied |
|---|---|---|
| Mandate identifier and version | Links the action to authority | No |
| Accountable owner | Shows who answers | No |
| Agent and model version | Supports version control | Agent role only in the action; model at file level |
| Task or case number | Limits purpose | Yes, at episode level |
| Information read before acting | Shows the basis | Yes |
| Action and exact values | Shows what happened | Yes |
| Approval: person, time, exact terms | Proves consent | Only as free text |
| Policy clause relied on | Allows a check of the reason | No |
| Result | Shows the effect | Yes |
| Time | Allows sequence tests | Yes in τ²-bench; no in earlier τ-bench |
| Integrity protection | Shows the record was not changed | No |

## Relation to standards

For orientation only. No conformity is claimed.

| Instrument | Where it meets the framework |
|---|---|
| ISO/IEC 42001:2023 | AI management system: layers 1, 2, 6 and 7 |
| ISO/IEC 27001:2022 | Information security management: layers 3 and 5 |
| ISO/IEC 23894:2023 | AI risk guidance: layer 2 |
| NIST AI RMF 1.0 | Functions Govern, Map, Measure, Manage: layers 1 to 7. A draft successor was open for comment in December 2026 |
| NIST CSF 2.0 | Govern, Identify, Protect, Detect, Respond, Recover: layers 1 to 5 |
| COBIT 7 | Governance and management objectives: layers 1, 6 and 7 |
| Singapore framework for agentic AI, version 1.5 | Bounded powers, human accountability, technical controls: layers 2 to 5 |

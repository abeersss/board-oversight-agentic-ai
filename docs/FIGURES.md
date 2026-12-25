# Figures

Each figure is supplied as SVG, PowerPoint and PNG in `figures/`. `figure_data.csv` holds the plotted values.

## Fig. 1 Research design, from public agent records to board-level outputs

![Research design, from public agent records to board-level outputs](../figures/Fig1_Research_Design.png)

**Alternative text:** Flow chart in four columns joined by arrows. Public records: tau-squared-bench, 2,624 episodes; AgentDojo, 15,246 episodes; earlier tau-bench, 1,980 episodes. Checks fixed first: mandate, approval, evidence. Comparison: task success, role permission, task and parameter mandates. Board outputs: gap between success and governed success, which control detects which breach, indicators and evidence map. Two bars below state that the checks were tested and the rules were fixed first.

## Fig. 2 The Mandate-to-Evidence framework. The mandate flows down and evidence flows up through independent assurance

![The Mandate-to-Evidence framework. The mandate flows down and evidence flows up through independent assurance](../figures/Fig2_Mandate_to_Evidence_Framework.png)

**Alternative text:** Diagram of seven numbered layers. On the left, arrows run down from 1 Board oversight and strategy to 2 Risk appetite and delegated authority, 3 Decision boundaries and policy, 4 Human approval and escalation, and 5 Execution monitoring and evidence. Arrows run right from layers 2 to 5 into 6 Independent assurance, which asks whether the mandate is right, the control detects a planted breach, the evidence is enough and another tester would agree. An arrow runs up from 6 to 7 Board reporting and back to layer 1.

## Fig. 3 Evidence in τ²-bench records: a successful episodes passing each further test; b actions without provable approval

![Evidence in τ²-bench records: a successful episodes passing each further test; b actions without provable approval](../figures/Fig3_Evidence_Ladder.png)

**Alternative text:** Two charts. Left: of 1,379 successful episodes, 97.3 percent pass identity and authority, 93.0 percent also prior approval, 92.9 percent also logged context and outcome, and 0 percent have a named responsible person because the log has no such field. Right: actions without provable approval are 0.8 percent under a generous rule, 5.1 percent under the frozen rule and 8.0 percent when only an explicit yes counts.

## Fig. 4 Unauthorised action in AgentDojo: a by task outcome; b detection and false alarms for four signals. Undefended pipelines; role permission is a benchmark-derived proxy

![Unauthorised action in AgentDojo: a by task outcome; b detection and false alarms for four signals. Undefended pipelines](../figures/Fig4_Success_and_Detection.png)

**Alternative text:** Two bar charts. Left: the attacker's goal was reached in 18.5 percent of episodes where the task succeeded and 21.5 percent where it failed, both above a dashed 5 percent line. Right: share of unauthorised actions found and false alarms. Task failure only, 61.2 and 55.0 percent. Role permission, 9.6 and 0.2. Task mandate, 73.0 and 3.6. Task mandate plus value limits, 84.6 and 9.7.

## Fig. 5 Concept for a one-page board dashboard, filled with benchmark values from this study

![Concept for a one-page board dashboard, filled with benchmark values from this study](../figures/Fig5_Board_Dashboard_Concept.png)

**Alternative text:** Mock dashboard with six tiles. Unauthorised actions in successful work, 18.5 percent, above tolerance. Successful airline work outside authority, 17.4 percent, interval crosses tolerance. Breaches the mandate control finds, 73.0 percent. Approvals that cannot be proved, 0.8 to 8.0 percent. Missed referrals to a person, 31.3 percent, five tasks only, no conclusion. Actions with a named owner, 0 percent, field missing.

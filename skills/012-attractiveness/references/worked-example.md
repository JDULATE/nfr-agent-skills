# Queue-screen visual example

This is a hypothetical design comparison, not an observed preference result.

## Inputs and preserved state

The screen shows synthetic jobs `job-slate` queued and `job-amber` failed.
Each row has a name, textual status, and the same permitted details action.
Candidate Original uses a dense border grid. Candidate Soft groups rows with
spacing and a quieter surface. Both keep status text and all actions.
The audience, viewport, and permitted brand changes must be supplied by the user.

| Checkpoint | Original | Soft | Carried state |
| --- | --- | --- | --- |
| Populated render | Same job names and states | Same job names and states | Task data unchanged |
| Visual prompt | Appeal question before task | Same question before task | Prompt and context retained |
| Recognition review | Status/action visible | Status/action must remain visible | No functional waiver |
| Response | See scripted rows below | See scripted rows below | Decision rule applied per audience |

## Requirement proposal

Illustrative example; confirm with the user/stakeholder:
Use a 5-point visual-appeal scale with the anchored prompt from the skill, retain
individual response categories and reasons, and ask which decision rule to apply.
Do not fabricate favorable responses or infer a population-wide preference.

## Concrete comparison and rejection

Produce the populated renders and a ledger: border treatment, spacing, and surface
all changed together. A preference for Soft would support that bundle only.
If its failed status becomes recognizable only on hover, reject that regression
under the preservation constraint rather than calling it an aesthetic trade accepted.

## Scripted evidence rows, not participant observations

Before (Soft, first draft): `job-amber` row renders as name plus a muted icon;
the text "failed" appears only on hover. Recognition review: failed status not
visible without interaction, so Soft is rejected under preservation.
After (Soft, repaired): the row renders "job-amber  failed  Details" with the
status text always visible; recognition review passes. Only this repaired Soft
enters the appeal comparison.

Invented responses on the 5-point scale (Original rating, Soft rating):

| Respondent | Audience | Original | Soft | Soft vs Original |
| --- | --- | --- | --- | --- |
| r-1 | operators | 4 | 2 | below |
| r-2 | operators | 3 | 3 | tie |
| r-3 | reviewers | 2 | 4 | above |

Applying the illustrative rule: operators have 0 above and 1 below, so Soft is
not preferred there; reviewers have 1 above and 0 below. Report a split by
audience and no overall preference; with one or two respondents per audience,
also report that the sample cannot support a general claim.

A faster details click would be task evidence; it would not answer the appeal
question. A screenshot judgment would not establish sentiment after a failed job.
No actual renders, audience responses, or task observations were collected here.

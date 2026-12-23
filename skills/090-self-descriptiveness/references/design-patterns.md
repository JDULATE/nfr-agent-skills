# Explaining state and action in context

Tie wording to actual application states and effects. Visible labels can be true
strings in a test while conveying the wrong state to the intended user.

## State-cue decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Different object states permit different actions but share one label | Map source state, affected object, visible status, enabled action, and effect together | Too many labels overwhelm a view; merging states with different actions removes the distinction users need | Exercise the matrix through normal views, inspect actual guards, and ask what state/action users infer without the key |
| A control is disabled with a generic or missing reason | Derive the label, enabled flag, and reason from the same guard (sketch below) | Static explanatory text goes stale when state changes; guard and reason must stay aligned | Change the prerequisite; check availability and reason change together and never describe another object's state |
| An initiated action can still fail or leave earlier state intact | Show pending until accepted completion evidence; show what remains after an error | Optimistic interaction may help, but success wording must not imply an unestablished effect | Pause, complete, and fail the action; compare actual state, next actions, and inferred effect at each point |

State-to-view sketch (pseudocode; one guard feeds both the control and its text):

```text
view_for(report):
  guard = can_submit(report)          # the same check the action enforces
  if report.state == "pending":   return ("Submitting -- waiting for confirmation", false, none)
  if report.state == "submitted": return ("Submitted", false, none)
  if not guard.ok: return ("Draft -- " + guard.unmet_reason, false, guard.unmet_reason)
  return ("Draft -- ready to submit", true, none)
```

An illustrative state/action task bound is 0 incorrect inferences on the agreed
fixtures; confirm with the user/stakeholder. This says nothing about message timing,
notification delivery, or general audience success outside those states.

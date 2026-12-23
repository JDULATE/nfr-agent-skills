# Repository-backed support decisions

Keep case evidence, support access, and remedy authority explicit. A runbook entry
is useful only if the support provider can follow its evidence-to-action path.

## Support decisions

| Observed evidence | Intervention | Trade-off | How to verify |
| --- | --- | --- | --- |
| Support lacks the revision, actor context, or reason that distinguishes likely causes | Add a scoped collector or diagnostic branch tied to that case question (sketch below) | More fields can expose unapproved data without distinguishing any action; Ask the user which fields are permitted | Generate a synthetic bundle under the support actor's access; compare allowed fields and forbidden markers with the agreed schema |
| A known branch has a documented action | Record what makes the action applicable and the affected actor's expected result afterward | Retry/reset may erase a symptom without resolving it; broad access can pass an admin demo while the user's issue remains | Exercise matching and mismatched preconditions, apply only the permitted remedy, and replay the user's task unchanged |
| Evidence cannot distinguish the branch, or support lacks remedy authority | Write an escalation proposal naming missing facts, owning role, and minimal reproducible context | A detailed proposal does not show another owner accepts the case; it implies no external contact or permission change | Supply an unknown reason or unavailable evidence source; check the result names what is missing instead of claiming resolution |

Reason collector sketch (pseudocode; reads ownership metadata only, never the
foreign job's content):

```text
reason_for(requested_job, requested_context):
  owner = owning_context(requested_job)        # metadata lookup only
  if owner is none or owner != requested_context:
    return "context_mismatch"                  # emit no job fields
  if status(requested_job) == "pending": return "pending"
  return "unknown"                             # escalation branch
```

An illustrative starting scope is 1 synthetic case bundle;
confirm with the user/stakeholder. Actual case classes, collection rights, permitted
remedies, resolution criteria, and escalation ownership need a supplied policy.
Code/config/test/runbook changes should enable that path, not manufacture extra
status records without a reproducible support decision.

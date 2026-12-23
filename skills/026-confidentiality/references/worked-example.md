# Cross-team report export

This fictional policy permits `reader-slate` to read report titles in `team-amber`,
but not internal notes. Another team's reports are forbidden to that recipient.
The export operation itself is allowed only for the approved view.

## Inputs, observations, and carried policy

Report `report-mint` has title `daily status` and protected note `SYNTHETIC_NOTE`.
A candidate view emits the title only. The same report can also appear in previews,
cached exports, and error details, which remain separate disclosure paths.

| Path/input | Approved recipient output | State/evidence to retain |
| --- | --- | --- |
| Normal export of report-mint | Title only | No SYNTHETIC_NOTE in emitted/received payload |
| Interface hides note, response still includes it | Forbidden marker reached recipient | Disclosure failure despite display mask |
| Cached export from another scope | No forbidden report contents | Actual cache view and scope policy |
| Export error | Only approved diagnostic fields | No marker in error/log recipient view |
| Narrowed policy with old queued view | Render under the current policy, as filled in the next section | Delayed-copy observation, not live-page assumption |

## Filled policy-narrowing case (fictional values)

At 09:00 an export of report-mint for reader-slate is queued with view `v1`
(title plus a summary field). At 09:05 policy rev 9 removes the summary field
for reader-slate. The worker sends at 09:07.

| Candidate rule | What reader-slate receives at 09:07 | Verdict |
| --- | --- | --- |
| Send the stored v1 payload | title and summary | forbidden field disclosed under the current policy |
| Re-render at send time under rev 9 | title only | meets the narrowed policy |
| Cache keyed by report only | v1 payload reused for later requests | stale disclosure to every later reader |
| Cache keyed by report, recipient, and policy revision | rev 9 entry rendered fresh | safe reuse |

Proposed rule: render the payload when it is sent, under the policy in force
then, and key any cache by report, recipient, and policy revision. Confirm with
the user/stakeholder; a copy delivered before 09:05 stays delivered and must be
reported, not declared undisclosed.

## Proposed disclosure gate

Illustrative example; confirm with the user/stakeholder:
Allow 0 protected-field disclosures in the agreed recipient/channel cases.
Keep an allowed title-only export as a positive control, rather than disabling
all exports and claiming the approved useful view still works.

## Interpretation and unknowns

An operation-level allow decision does not answer which fields may be learned.
If the marker reaches a log destination that cannot be inspected, report the gap;
do not infer absence from the now-redacted normal response.
Previously delivered contents cannot be declared undisclosed by editing the UI.
No real exports, cache retrievals, or recipient observations were executed here.

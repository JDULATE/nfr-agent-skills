# Readiness for a new bulk workflow

This is a fictional evidence ledger. The episodes and defect records below are
scenario inputs, not observations of this repository or a production service.

## Intended use and history inputs

Release `release-slate` ran ordinary single-record imports in context `context-mint`.
Release `release-amber` adds bulk correction for a new operator group. Old deployment
age and single-record success do not establish experience of the new bulk path.

| Input record | Evidence content | Readiness output | Carried gap |
| --- | --- | --- | --- |
| episode-slate | Actual single-record operation on release-slate | Relevant to unchanged single-record path | Not bulk use |
| defect-amber | Repeated import failure, marked closed after patch | Code-fixed claim only | Relevant follow-up absent |
| defect-mint | Same suspected symptom after patch under new ticket | Possible recurrence retained | Cause linkage needs inspection |
| plan-bulk | Proposed future bulk qualification | Planned evidence only | No actual bulk experience |

## Separating shared cause from coincident symptom

Fictional details for defect-mint: defect-amber failed with "row lock timeout" in
`import/batch_writer` on release-slate; its patch (revision rev-41) added a retry.
defect-mint shows the same message on release-amber, but in `bulk/corrector`,
which rev-41 did not touch, and only during bulk runs over 500 rows.

| Evidence | Points to shared cause? | Result |
| --- | --- | --- |
| Same error text | Weak: the lock timeout has many producers | Not sufficient alone |
| Different code path, untouched by rev-41 | Against recurrence of the same defect | Treat as a new defect candidate |
| Only on the new bulk path | Ties it to unexercised bulk use | Bulk readiness stays unresolved |

So defect-amber's fix is not disproved, and the bulk path gains an open defect.
Confirming either reading needs a reproduction on each path, not ticket wording.

## Proposed review scope

Illustrative window; confirm with the user/stakeholder:
Review the available last 30 days of actual operation and defect handling. This
is a proposal for finding evidence, not a universal minimum age or readiness cutoff.
Ask which intended-use conditions and follow-up evidence the decision owner requires.

## Concrete repository work and interpretation

Read the code change introducing bulk correction, deployment revisions, and defect
artifacts. Link the suspected recurrence without declaring its cause proven.
Add missing follow-up locations to the evidence ledger, and separate the planned
bulk trial from historical episodes rather than filling its output in advance.

A narrow assessment may support unchanged single-record use while leaving wider
bulk readiness unresolved. Closing the new ticket or increasing the release age
does not supply missing demonstrated operation. No maturity certification or
prediction of a future failure-free interval follows from this fictional record.

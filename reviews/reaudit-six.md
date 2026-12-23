# Re-audit of six repaired skills

Scope: 023 comprehensibility, 106 understandability, 018 communicativeness,
024 comprehensiveness, 038 distributivity, 056 integratability. Each was scored
independently from CONTRIBUTING.md, the quality rubric, the disambiguation map,
its SKILL.md, all of its references and its eval file. The prior batch 4, 5 and
14 audits were read afterwards, only to check their must-fix and should-fix
items for these six skills.

Mechanical checks: `python scripts/validate_skills.py --only 23,106,18,24,38,56`
reports 0 errors; `python -m unittest tests.test_routing_guard` passes. The
`check_descriptions.py` overlap output for these ids flags only vague clarify
prompts ("Clarify this for readers.", "Is the documentation enough?"). Those
prompts are meant to trigger the Clarify guard, so the flags are expected.

Combined footprint (SKILL.md plus linked references, in lines): 023 187, 106 212,
018 230, 024 240, 038 244, 056 254. SKILL.md bodies run 128-142 lines.

## 023 comprehensibility

Rubric: 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 5: rules 1 and 2 have not changed and still overlap `readability`. That skill's
  rule 1 ("swap a domain term for a supposedly simpler synonym") and its last rule
  ("retain an obligation's actor, condition, exception") carry the same acceptance
  as 023's "bind ambiguous pronouns to the actual actor" and "replacing the term with
  a familiar but different concept". The batch 4 fix (item 19) gave ownership of
  synonym substitution to 023, but the copy in 078 was never removed. That repair
  belongs in 078, which is an approved pilot and needs the user's authorization to edit.

Guard: Clarify quotes the eval `routing_question` exactly ("Is the problem this
explanation's meaning, reading structure, or a whole-system mental model?").
Both offered siblings have a backticked route bullet: `readability` and
`understandability` (line 21-22). The description's Ask clause now agrees with
the guard's three options.

Worked example: the inputs (the fixture permission contract, the original and
candidate text) are filled. The failing case is the "Answerable from original"
column (No / No / Partly / No). The before/after is literal ("Approval expands
visibility." versus the three-sentence candidate). Pass.

Remaining must-fix: none.

Prior items (batch 4):
- Fix 1 (guard siblings missing from Use when): resolved.
- Fix 6 (description Ask disagrees with routing question): resolved.
- Fix 8 (no failing case in answer key): resolved.
- Fix 18 (duplicate three-question limit): resolved.
- Fix 19 (rule ownership duplicates): not resolved for 023/078. The duplicate is on
  the readability side, so it is not a 023 defect. It is still why item 5 scores 1.
- Fix 20 (design guide as bullets, not a decision table): resolved.

## 106 understandability

Rubric: 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:2, 10:2 = **20/20**.

Guard: Clarify quotes the routing question exactly. Both offered siblings have a
route bullet: `comprehensibility` and `comprehensiveness` (line 19-20).

Worked example: the inputs are filled (source outline, four carried checkpoints,
three keyed questions). The failing case is the API -> worker -> ready diagram
with two wrong predictions written out against the key. The after state is the
literal source outline. Pass.

Remaining must-fix: none.
Note (not must-fix): the description says "Not for ... reading flow (see readability)",
but Use when / Don't use when has no `readability` bullet. The guard does not offer
readability, so the handoff is unaffected. One route line would make the body and
description agree.

Prior items (batch 4):
- Fix 3 (guard siblings missing from Use when): resolved.
- Fix 5 (description addressed a non-existent host routing step): resolved;
  it now reads "Ask the user if the gap is the system model, one explanation, or missing topics."
- Fix 15 (wrong predictions asserted, not shown): resolved.
- Fix 18 (duplicate question limit): resolved.
- Fix 19 (rule 1 duplicates self-descriptiveness): resolved; it now names the
  component whose record makes the result authoritative.
- Fix 20 (decision table and ownership sketch): resolved.

## 018 communicativeness

Rubric: 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:2, 10:2 = **20/20**.

Guard: Clarify quotes the routing question exactly. Its "current-state context"
and "interpretation of an explanation" options map to `self-descriptiveness`
(line 19) and `comprehensibility` (line 22-23). `visibility` is also routed (line 20-21).

Worked example: the inputs are filled (user-slate, export-amber, the event semantics).
The failing case is the literal "Before" trace: the toast expires unseen, old progress
overwrites it, and the returning user sees "Preparing result". The "After" trace and a
negative failure trace follow. The 5-second timing is labeled illustrative and carries
"confirm with the user/stakeholder". Pass.

Remaining must-fix: none.

Prior items (batch 5):
- Fix 1 (no `comprehensibility` route): resolved.
- Fix 6 (`visibility` boundary missing): resolved in both the description and Use when.
- Fix 7 (duplicate question limit): resolved.
- Fix 14 (no original failing trace): resolved.
- Fix 16 (rules 1-3 transferable to visibility): resolved. Rule 1 is now about the
  recipient, rules 2-3 are merged into one task-keyed delivery-precedence rule, and the
  status-precedence safeguard now sits in Verification.

## 024 comprehensiveness

Rubric: 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:1, 9:2, 10:2 = **19/20**.
- Item 8: the worked example's "after" text gives operational advice that no fixture
  fact supports. The example then says that advice is not advice (see the must-fix below).

Guard: Clarify quotes the routing question exactly. Its "passage unclear" and
"system model" options map to `comprehensibility` (line 20) and `understandability`
(line 21). `completeness` is routed too (line 19), and Clarify separates a supplied
fixed inventory (line 33-34).

Worked example: the inputs are filled (import-slate, records-amber, the accepted and
rejected behavior, two audiences, four reader questions). The failing case is the map
row "Missing subject". The before/after excerpt is literal. Pass on structure; one
content defect follows.

Remaining must-fix:
- `references/worked-example.md`, after excerpt: "Whether a restart is safe is not
  yet documented; do not restart until the owner confirms it." Two lines later it says:
  "the restart sentence keeps the unknown as an owned gap rather than advice."
  The input table also labels this row "Owned source/policy gap, not invented
  advice". Defect: misleading. The excerpt adds an operational directive ("do not
  restart") that the fixture does not support, and then denies that it is advice.
  The "owner" is never filled in the inputs either. Proposed fix: add an input line,
  "Restart-policy owner: import-service maintainer role (fictional)", and change the
  sentence to "Whether a restart is safe is not yet documented; this is an open item
  owned by the import-service maintainer role." Keep the closing sentence as it is.

Minor (not must-fix): "valid rows are accepted and imported" adds "imported" to the
fixture's "accepts valid rows". Tolerable, but "accepted" alone stays nearer the fixture.

Prior items (batch 5):
- Fix 2 (guard siblings missing from Use when): resolved. The optional rewording of
  `routing_question` to name a fixed-list branch was not applied. Frozen eval
  questions need the user's authorization to change, and Clarify line 33-34 covers
  the fixed-inventory case. Treated as resolved.
- Fix 7 (duplicate question limit): resolved.
- Fix 12 (remediation never written): resolved.
- Fix 13 (depth criterion undefined): resolved (labeled illustrative depth test).
- Fix 19 (rules 2 and 4 shared safeguards): resolved. The exclusion ledger moved
  to Verification, and rule 2 is now about sibling-artifact credit.

## 038 distributivity

Rubric: 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:2, 10:2 = **20/20**.

Guard: Clarify quotes the routing question exactly. Its "measuring growing load" and
"admitting extra resources" options map to `scalability` (line 22) and `expandability`
(line 23). `interoperability` is also routed.

Worked example: the inputs are filled, including the refused-job policy and the
policy owner. The failing case is a literal trace: east applies Kestrel after
retirement. The remediation is a stage-by-stage trace that matches the pseudocode
(the paused check runs before the owner check). A failing handoff branch and an
eligibility control are included, each with carried state. Pass.

Remaining must-fix: none.
Notes (not must-fix): the Use when bullet "Identify whether replicas may read, write,
or merely hold a copy." is an instruction, not a use condition; it would fit better
in Specify. In Specify, "before designing reversible changes" uses "reversible" without
defining it.

Prior items (batch 14):
- Fix 2 (description pointers): resolved.
- Fix 3 (`expandability` missing from Use when): resolved.
- Fix 4 (eligibility control carried state): resolved.
- Fix 5 (Kestrel disposition): resolved (policy row plus Re-dispatch row).
- Fix 9 (duplicate question limit): resolved.
- Fix 16 (rule 2 transferable to mobility): resolved. The fencing rule moved to
  Verification, and a new rule covers no-owner behavior.

## 056 integratability

Rubric: 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:2, 10:2 = **20/20**.

Guard: Clarify quotes the routing question exactly. Its "exchanged meaning" and
"already packaged deployment" options map to `interoperability` (line 23) and
`installability` (line 24-25).

Worked example: the inputs are filled (interfaces, host config, queue and worker
state, allowed edits, owner, effort procedure). The failing case is literal:
`MissingPrerequisite("inbox_address")`, with the worker never started. The after state is
literal, and a missing-prerequisite negative and a registration/waiting case with a
ledger row are included. Pass.

Remaining must-fix: none.
Minor (not must-fix):
- The before state already returns a named `MissingPrerequisite("inbox_address")`,
  yet the ledger task reads "Add explicit mapping and prerequisite check". This
  suggests the check did not exist before. Suggest "Replace the inbox_address lookup
  with an explicit jobs_address mapping" as the task text.
- The registration variant returns `MissingPrerequisite("queue_registration")`, but
  the composition sketch has no registration check. Add one line to the variant:
  "compose checks the registration before make_transport".

Prior items (batch 14):
- Fix 1 (description ask with non-sibling option): resolved.
- Fix 6 (no registration/waiting example; inconsistent before string): resolved.
- Fix 9 (duplicate question limit): resolved.
- Fix 10 (repeated guard question in Clarify): resolved.
- Fix 16 (rule 3 transferable to portability): resolved. The surface rule moved
  to Verification, and a waiting-as-work rule was added.

## Summary

| Skill | Score | Zeros | Guard quote and sibling routes | Example (inputs, failing case, before/after) | Remaining must-fix | Prior must-fix resolved |
| --- | --- | --- | --- | --- | --- | --- |
| 023 comprehensibility | 19/20 | none | yes | yes | none | all (fix 19 is outstanding on the 078 side) |
| 106 understandability | 20/20 | none | yes | yes | none | all |
| 018 communicativeness | 20/20 | none | yes | yes | none | all |
| 024 comprehensiveness | 19/20 | none | yes | yes | 1 (restart advice in worked example) | all |
| 038 distributivity | 20/20 | none | yes | yes | none | all |
| 056 integratability | 20/20 | none | yes | yes | none | all |

Verdicts:
- 023 comprehensibility: PASS
- 106 understandability: PASS
- 018 communicativeness: PASS
- 024 comprehensiveness: FAIL until the restart sentence in `references/worked-example.md` is fixed (score is otherwise passing)
- 038 distributivity: PASS
- 056 integratability: PASS

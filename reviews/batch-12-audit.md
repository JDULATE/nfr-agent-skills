# Batch 12 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 12 in nfr-list.json (9 analyzability, 30 controllability, 33 debuggability, 64 manageability, 70 observability, 71 operability, 84 replicability, 113 visibility), every reference file under those skills, and the matching `evals/NNN-slug.json`. The authoring guide (CONTRIBUTING.md), rubric, disambiguation map and allowlist provide the contract; batch-9-audit.md was read only as a format model. No other review file was used as evidence. The audit reads the current working tree, which carries uncommitted edits to all eight SKILL.md files (routing guard, description wording, an added rule in some skills); findings apply to that state. This is an agent review, not an independent human or blinded evaluation. No skill, eval, catalogue, index or validator was changed.

- **Two descriptions carry clarifying "Ask" sentences that do not work as routing boundaries.** Manageability's "Ask the user what fleet policy needs reconciliation." is an in-skill parameter question. It separates no sibling, and the host cannot act on it before loading the skill. Operability's "Ask the user: whole task, single command, or support case?" contradicts its own Clarify guard ("...or fleet-wide policy coordination?"). Its "support case" answer has no hand-off target, because `supportability` is missing from its Use when / Don't use when list. The guard tells the agent to hand off only to siblings in that list, so that branch cannot be carried out. The description Asks in Debuggability, Observability and Replicability agree with their guards; they are redundant but not wrong.
- **Analyzability and Traceability claim the same change-impact trigger.** Analyzability's description uses "what breaks if we remove this field". Traceability's description, outside this batch, uses "what breaks if we delete this function". Analyzability's description names neither traceability nor modifiability, although its body routes to `traceability`. Its routing question has no traceability option either. This routing collision is the most important description defect in the batch.
- **Controllability's worked example contradicts its own Verification.** The missing-feedback probe says the result is "unconfirmed, even if inspection later finds intake paused". Verification lists "worker-state inspection" as evidence. An agent cannot tell whether a state inspection counts as applied feedback.
- **The worked examples are well filled, with failing cases, remediations and honest limits.** All eight have a filled record table, a failing before-state, a remediation with actual fixture outputs and a limits paragraph that refuses production causality. The arithmetic was recomputed and holds: Replicability 2 - 1 + 3 = 4 against 2 + 3 = 5; Visibility ages 200 - 100 = 100 > 50 (stale) and 200 - 180 = 20 (fresh); Debuggability split-once on "=" gives `red;value=7`. The gaps that remain are small:
  - Visibility never names the initial revision `fern` that its ordering probe depends on.
  - Observability omits attempt-ash's queued event.
  - Operability asserts, rather than shows, a fresh operator's resume context on the ordinary branch.
  - Replicability never exercises its mounted-workspace rule.
- **Rules of thumb are mostly specific or partly specific, but each skill has exactly four.** Of 32 rules, 8 are transferable, 13 partly transferable and 11 specific. CONTRIBUTING.md requires every transferable bullet to be moved or deleted before commit, so the 8 transferable bullets are contract defects. Every skill sits at the minimum count of four. That uniformity is a templating signal, though it cannot prove the counts were not driven by content.
- **Repository actions are concrete.** Every design guide is a decision table (evidence, then intervention and trade-off, then verification) with 4-6 rows and a pseudocode sketch. A coding agent can turn them into code or config: contract edges and an adapter, an ordered desired-state control loop with a stale-command fence, a capture before conversion, a per-target assignment and exception ledger, semantic lifecycle events with attempt and parent ids, an ownership preflight with resume and handoff, a package that rejects an omitted semantic input, and a subject-scoped status query with stale and unknown branches.
- **No invented standards, unlabeled numbers or unsupported tools were found.** No skill in this batch cites an allowlisted standard; Operability, id 71, would be permitted to cite ISO/IEC 25010 but does not. The only number used as a criterion, Visibility's 50 ms freshness budget, is labeled illustrative and paired with "confirm with the user/stakeholder".

## Structure and description measurements

Measured with a script over the working tree. Line counts include blank lines. Body excludes frontmatter. Combined is the full SKILL.md plus all its references. Rules, done items and failure modes are counted bullets in those sections. These are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 009 analyzability | 278 | 122 / 127 | design-guide.md: 37; worked-example.md: 81 | 245 | 4 / 7 / 4 |
| 030 controllability | 301 | 121 / 126 | design-guide.md: 36; worked-example.md: 69 | 231 | 4 / 7 / 5 |
| 033 debuggability | 345 | 122 / 127 | design-guide.md: 33; worked-example.md: 70 | 230 | 4 / 7 / 4 |
| 064 manageability | 334 | 127 / 132 | design-guide.md: 36; worked-example.md: 72 | 240 | 4 / 8 / 5 |
| 070 observability | 337 | 129 / 134 | design-guide.md: 32; worked-example.md: 77 | 243 | 4 / 8 / 5 |
| 071 operability | 340 | 127 / 132 | design-guide.md: 32; worked-example.md: 75 | 239 | 4 / 8 / 5 |
| 084 replicability | 330 | 126 / 131 | design-guide.md: 35; worked-example.md: 74 | 240 | 4 / 8 / 5 |
| 113 visibility | 335 | 130 / 135 | design-guide.md: 30; worked-example.md: 75 | 240 | 4 / 8 / 5 |

All descriptions are within the 60-350 limit. Debuggability, at 345, has almost no room left. All bodies are within the 80-180 target, all references are under 150 lines and all design guides are under 80. `validate_skills.py --only 9,30,33,64,70,71,84,113` reports 0 errors, and the full unittest suite passes (50 tests). `check_descriptions.py` flags heuristic pairs: generality/portability against replicability, self-descriptiveness against visibility, and unresolved "The logs aren't helping." These are lexical heuristics, not routing results.

### Clarify guard check

| Skill | Guard question options | Each option's sibling present in Use when / Don't use when? | Verdict |
| --- | --- | --- | --- |
| 009 | cause map / replay one bug / running-system evidence | debuggability yes, observability yes | Correct; lacks a traceability option although the body routes there |
| 030 | one command / operator task / fleet policy | operability yes, manageability yes | Correct |
| 033 | isolate failure / wider dependencies / test seams | analyzability yes, testability yes | Correct |
| 064 | many targets / one command / one operator task | controllability yes, operability yes | Correct |
| 070 | infer state / status display / replay one defect | visibility yes, debuggability yes | Correct |
| 071 | operator task / single command / fleet policy | controllability yes, manageability yes | Correct, but the description asks a different question (support case) whose sibling is absent |
| 084 | another executor / same setup / product moves | repeatability yes, portability yes | Correct |
| 113 | visible status / infer hidden state / message at event | observability yes, communicativeness yes | Correct |

## Per-skill findings

Transferable means the whole bullet could serve the named sibling unchanged. Partly means the technique transfers but the acceptance framing would need changing. Specific means the sibling has a different acceptance question. These verdicts are editorial judgments under the repository conventions.

### 009 analyzability

**Description and boundary:** Cause and change-impact mapping across boundaries is clearly separated from single-execution localization and from adding signals. The description does not state the boundary against `traceability`, even though traceability's description claims "what breaks if we delete this function". It also omits `modifiability` ("how much code will this edit touch"). The trigger "what breaks if we remove this field" therefore lands in a three-way tie that the description does not acknowledge. The routing question offers no traceability option.

**Repository actions and design depth:** The skill produces a contract-edge map, a hypothesis ledger with a discriminating check per candidate, adapter modeling, and "focused contract checks or missing dependency documentation". These are concrete docs, test and adapter outputs. The "Selecting a repair" section is three lines and gives no decision rule for choosing between repairing a contract and adding an adapter.

**Worked example:** Every input is filled: revision, delivery, both contracts, adapter "none", consumers, candidates and excluded boundary. A failing diagnosis ("the queue is broken") is contradicted by the receipts, and a discriminating check (`{total: 7}` produces a row) supports the schema explanation. The change-impact branch shows a before (dashboard rejects `{value: 7}`) and an after (an explicit adapter, both accept 7). Causal claims are bounded to the synthetic graph. The "remediation" in the cause branch is a discriminating test, not a system fix. The system fix appears only in the change-impact branch, which mixes the two questions.

**Three weakest passages:**

- `SKILL.md` description: "what breaks if we remove this field" - This duplicates traceability's trigger with no stated boundary, which is a routing collision.
- `SKILL.md` Rules of thumb: "Do include configured asynchronous and generated readers when their consumption is grounded in repository evidence; request routes alone do not bound impact." - This duplicates the Verification sentence "Inspect runtime configuration for consumers omitted from static imports" and transfers unchanged to traceability.
- `references/design-guide.md`: "Repair the violated contract or introduce a reviewed adapter." - It names two interventions without saying when to choose either one or how to verify the choice.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do model actual consumption, not component co-location; sharing a deployment does not establish that a component reads the changed field. | modifiability | Transferable | Bounding one change's ripple also requires actual readers rather than co-deployed components. |
| 2. Do propagate meaning through adapters before declaring transitive impact; a field rename can be absorbed by a mapping without changing its consumers. | modifiability | Transferable | The edit surface of a rename likewise depends on whether an adapter absorbs it. |
| 3. Do include configured asynchronous and generated readers when their consumption is grounded in repository evidence; request routes alone do not bound impact. | traceability | Transferable | A complete forward and reverse trace also has to include configured and generated readers. |
| 4. Don't assert a cause from a dependency edge or a timestamp ordering alone; show that the upstream value reached the failing component and changed its result. | debuggability | Partly | Value-reached evidence is also localization technique, but here the claim is about a class of failures across boundaries. |

Transfer counts: 3 transferable; 1 partly; 0 specific.

**Rubric:** 1:1, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:2, 10:2 = **18/20**.
- Item 1: the description lacks the traceability and modifiability boundary for its own change-impact trigger.
- Item 5: three of four rules transfer unchanged, and none asks the distinctive question of competing system-level explanations.

### 030 controllability

**Description and boundary:** Accepted versus applied state, target addressing and in-flight policy are distinct from task flow and fleet policy. The description's third exclusion is `visibility` ("status display"). The map's contrast for this entry is `observability` ("inferring state without changing it"), which the description omits. The Use when / Don't use when list also omits visibility, which the description names.

**Repository actions and design depth:** The skill gives an ordered control loop with an authorization check, absolute desired state, a stale-order fence, a separate control reader and published applied state. Rows on incarnation mismatch and duplicate commands are directly implementable. It honestly states that the sketch "assumes one ordered control owner".

**Worked example:** The record is fully filled: actor scope, both workers, intake, active and queued work, policy, orders and the unknown rule. The failing receipt-only pause leads to `next_claim = job-next`. The after table covers pause, duplicate pause, active job finishing and resume, and there are supersession (order 9 against 8) and missing-feedback probes. Gaps:
- The after table ends at "job-next may now be claimed" and never observes the claim.
- No unauthorized-actor probe exercises "authorized for worker-ash only".
- The missing-feedback probe contradicts Verification (see below).

**Three weakest passages:**

- `references/worked-example.md`: "The operator-facing result is unconfirmed, even if inspection later finds intake paused." - This conflicts with Verification's "worker-state inspection". It does not say whether an inspection tied to command id and order is acceptable applied evidence.
- `references/worked-example.md`: "command-resume | order 8, running | running | job-next may now be claimed" - "may" leaves the resume effect unobserved. The done item "pause blocks new claims without disabling resume" needs an observed claim.
- `SKILL.md` description: "Not for status display (see visibility)" - This names a weaker contrast than the map's observability boundary, and it is not reflected in Use when / Don't use when.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do distinguish accepted intent from applied worker state; a queued pause cannot establish that the worker has stopped claiming new jobs. | operability | Partly | Receipt-versus-outcome transfers; here the acceptance object is one transition's applied state, not a task artifact. |
| 2. Do express a requested end state rather than a blind toggle when the operator must verify a specific state; duplicate toggles can reverse that intent. | manageability | Specific | Idempotent absolute command semantics are a property of a single control, not of fleet policy reconciliation. |
| 3. Do keep the control reader reachable while work intake is paused; otherwise the same pause can remove the operator's path to resume. | operability | Specific | Self-disabling control channels are a control-mechanism question that no sibling asks. |
| 4. Do fence a superseded command against the newer applied intent; an old resume must not silently undo a later pause for the same worker. | manageability | Partly | Revision ordering also matters for policy assignments, but per-target command supersession is the framing here. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:2, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 3: the example's missing-feedback rule contradicts Verification, so an agent cannot decide whether state inspection confirms a transition.

### 033 debuggability

**Description and boundary:** One reproducible execution and its first divergence are clearly separate from system-level analysis and test seams. The description's embedded question ("trace one execution or analyze sources and dependencies?") is a two-way subset of the three-way guard question and omits the testability option. It is consistent but redundant.

**Repository actions and design depth:** The skill specifies a capture before conversion, a recorded response fixture for changed live dependencies, reduction under the original symptom predicate, source and build mapping, and a corrective experiment that keeps a malformed case. These are concrete instrumentation and test steps. The guide is the shortest of the batch and has no example of resolving a mismatched build.

**Worked example:** Every input is filled: revision, input, grammar, expected result, initial state, dependencies, symptom, location and carried state. A failing case (the first-equals suffix) leads to a captured divergence, and a before/after table covers three inputs, including a still-failing malformed value. Causal claims are bounded; limits list duplicate keys, escaping and missing fields. The trace-to-source mapping (Rule 3, done item 5) is never exercised.

**Three weakest passages:**

- `SKILL.md` Rules of thumb: "Don't suppress the exception and call the execution understood; preserve a supported explanation of where the expected path first diverges." - The generic anti-masking advice duplicates failure mode 4 and transfers to analyzability.
- `references/worked-example.md`: "| Captured location | conversion call after first-equals selection |" - The location is descriptive and not tied to a revision-mapped line, so Rule 3 and done item 5 have no demonstration.
- `references/design-guide.md`: "Use a small corrective experiment at the implicated boundary." - The guide gives no acceptance rule for when a corrective experiment confirms localization rather than masking.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do inspect the value before the operation that finally throws; a late exception can identify the symptom while hiding an earlier selection defect. | analyzability | Partly | Upstream-value reasoning also applies there, but expression-level inspection inside one execution is the specific act. |
| 2. Don't suppress the exception and call the execution understood; preserve a supported explanation of where the expected path first diverges. | analyzability | Transferable | System analysis likewise must not hide a symptom and declare its cause established. |
| 3. Do map captured stack locations to the source revision that produced them; a nearby line in another build is not a localized expression. | analyzability | Partly | Revision matching is shared, but stack-to-build mapping serves single-execution localization. |
| 4. Do confirm the original symptom after each input reduction; a smaller input that fails differently has localized another defect, not this one. | testability | Specific | Symptom-preserving reduction of a captured failing input is specific to debugging one failure. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 5: one transferable rule remains, which the contract requires to be moved or deleted.

### 064 manageability

**Description and boundary:** Fleet policy, adoption, exceptions and inventory are clearly distinct from a single task, a single command and a configuration transition. The sentence "Ask the user what fleet policy needs reconciliation." is not a sibling boundary and spends 51 characters of the description on in-skill parameter gathering.

**Repository actions and design depth:** The skill gives a per-target desired/observed ledger, exceptions stored separately with owner and end condition, retirement under a new inventory revision, an incarnation check and reconciliation from the hierarchy. The sketch is directly implementable and admits that it needs "a declared observation freshness rule".

**Worked example:** The record is fully filled: inventory, incarnations, authority, base policy, initial observed policy, exception, owner, end condition, reachability and freshness. The failing "fleet applied" receipt is followed by a remediated per-target table, reconnect and exception-end cases, a replacement probe and a retirement probe. The retirement probe sits under "## Requirement example", which mislabels it.

**Three weakest passages:**

- `SKILL.md` description: "Ask the user what fleet policy needs reconciliation." - This is a vacuous routing label; it distinguishes no sibling.
- `references/worked-example.md`: "## Requirement example / For a retirement probe, remove cedar/root under a new inventory-sprout" - A probe is filed under the requirement heading, so the requirement statement and the test case blur together.
- `references/design-guide.md`: "observed = read_agent_state(target)" - The sketch reads observation immediately after publishing, with no freshness predicate or wait. The text admits the gap, but the sketch does not mark where that predicate belongs.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do retire assignments when a target leaves the managed inventory; a decommissioned node is not an unreachable node awaiting ordinary policy convergence. | operability | Specific | Inventory membership lifecycle belongs to fleet administration, not one task flow. |
| 2. Do calculate exceptions at the target assignment, not by mutating the shared base policy; one diagnostic node must not make every node verbose. | reconfigurability | Specific | Base-versus-exception precedence across targets is distinct from one configuration transition. |
| 3. Do bind administration to stable target identities and incarnations; a replacement node must have its assignment evaluated rather than inherit an old name's exception. | controllability | Transferable | Controllability's own guide already rejects commands to a "recycled display name" and a mismatched incarnation. |
| 4. Do reconcile from the declared policy hierarchy, not a neighbor's effective state; that neighbor may have a legitimate local exception. | operability | Specific | Choosing the source of desired state across a fleet is a manageability acceptance question. |

Transfer counts: 1 transferable; 0 partly; 3 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 5: Rule 3 transfers to controllability.
- Item 9: the description carries a non-routing Ask sentence, and the example mislabels a probe as a requirement.

### 070 observability

**Description and boundary:** Inferring hidden state from signals is clearly separate from status display, measurement definition and defect replay. The description's Ask agrees with the guard but is redundant with it.

**Repository actions and design depth:** The skill gives semantic lifecycle events with job, attempt and parent ids, owner fields on both sides of a handoff, an ambiguity state for missing evidence, and an ordering contract before clock subtraction. These are concrete instrumentation changes, and blind inference against a fixture is a real check.

**Worked example:** The record is well filled, with a failing `accepted/retrying/done` stream. The remediated sequence (10-16) has inferences at 11, 13, 15 and 16, and the loss probe removes 14 and 15, then parent=ash. Gaps:
- Attempt-ash starts at sequence 10 "claimed", so the initial queued state, which is listed in the record and the sketch, is never emitted or inferred.
- Sequence 12 carries "archive unavailable" as an event payload. The fixture scripts it, so this is acceptable, but it sits beside the rule that a wait signal does not give a cause.
- Should-trigger prompt 4 in the eval says "infer why the running system produced no result", which is in tension with Report's "do not promote it to an untested explanation of why".

**Three weakest passages:**

- `references/worked-example.md`: "| 10 | ash / absent | claimed | worker-ash |" - The remediated stream starts after the queued phase, so queued-versus-claimed discrimination for the first attempt is not demonstrated.
- `SKILL.md` Rules of thumb: "Don't read the absence of an error event as success; require a positive completion signal so missing telemetry stays distinguishable from finished work." - This mirrors Visibility's unknown-not-queued rule and transfers unchanged.
- `SKILL.md` Done checklist: "Review collection loss, field exposure, and retention." - "Review" has no pass condition; the item is not objectively checkable.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do select signals that distinguish the named hidden states; many identical "working" messages cannot separate queued work from a blocked owner. | debuggability | Partly | Collecting a discriminating value transfers; here the discrimination is among runtime states, not one execution's divergence. |
| 2. Do preserve logical-job identity alongside distinct attempt and parent identities; overwriting the attempt id can make a retry look like unrelated new work. | visibility | Specific | Retry lineage for inference is not part of exposing a subject's status. |
| 3. Do place ownership evidence on both sides of an asynchronous handoff; a producer's enqueue success does not identify the worker currently responsible. | operability | Partly | Operability also needs the current owner to be inspectable, but for task branching rather than state inference. |
| 4. Don't read the absence of an error event as success; require a positive completion signal so missing telemetry stays distinguishable from finished work. | visibility | Transferable | A status view equally must not render absent data as a real state. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 5: one transferable rule.
- The non-objective "Review" done item and the missing queued event are noted but do not bring items 7 or 4 below 2.

### 071 operability

**Description and boundary:** A complete task with entry, branches and exit or handoff is clearly distinct from a command and from fleet policy. The description's embedded question ("whole task, single command, or support case?") differs from the guard ("...or fleet-wide policy coordination?"). It points to `supportability`, which is absent from Use when / Don't use when, while that list routes to `recoverability`, which the description omits. The guard's "hand off to that skill" rule cannot be carried out for a "support case" answer.

**Repository actions and design depth:** The skill gives an ownership and checkpoint preflight, resumption from the committed boundary, deletion limited to verified uncommitted staging, an exported resume context, and exit inspection of the published artifact. The procedure sketch is concrete, and it explicitly refuses to authorize deleting unknown partial artifacts.

**Worked example:** The record is fully filled: authority, desired content, chunk mapping, initial owner, manifest, partial output, staging, resume rule and handoff owner. The failing rerun produces A, A, B, C while returning success. The after record holds literal committed, staging and published values. The blocked case shows a literal handoff record and states the absent-evidence branch. On the ordinary branch, "Emit resume context identifying that state" has no literal record, so "A fresh operator can verify this outcome" is asserted rather than shown.

**Three weakest passages:**

- `SKILL.md` description: "For operator trouble, Ask the user: whole task, single command, or support case?" - This contradicts the guard question and points to a sibling missing from Use when / Don't use when.
- `references/worked-example.md`: "Emit resume context identifying that state and the remaining Birch/Cedar work." - The ordinary-branch resume context is unfilled, unlike the blocked-branch record.
- `SKILL.md` Rules of thumb: "Do make current task ownership inspectable before an operator acts; a second operator who cannot see the owner can start a conflicting writer." - This overlaps Rule 2 (branch on inspectable current state) and Workflow step 3 ("If another writer owns the task, then stop at the defined handoff").

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do give the task an observable entry and exit predicate; a successful command receipt cannot stand in for a completed export artifact. | controllability | Partly | Receipt-versus-effect transfers; the task-level exit artifact is the operability framing. |
| 2. Do branch the procedure on inspectable current state, not the remembered last command; an operator taking over mid-task needs the same decision inputs. | recoverability | Partly | Restoration also uses inspected state, but mid-task operator takeover is the acceptance context here. |
| 3. Do make an interrupted task yield its resume context as an operator-facing artifact; private process memory cannot support the next operator's continuation. | recoverability | Specific | A human-continuable resume artifact is a property of the operator task, not of restored service state. |
| 4. Do make current task ownership inspectable before an operator acts; a second operator who cannot see the owner can start a conflicting writer. | observability | Partly | Ownership evidence across handoffs is shared; preventing a conflicting operator action is the operability framing. |

Transfer counts: 0 transferable; 3 partly; 1 specific.

**Rubric:** 1:1, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 1: the description's clarifying question conflicts with the guard and names a sibling the body cannot hand off to.

### 084 replicability

**Description and boundary:** Independent reconstruction by another executor or environment is clearly distinct from same-setup reruns and platform migration. The Use when line about "data copies or additional running instances" is a legitimate alias-disambiguation Ask; there is no catalogue sibling for data replication. The description's Ask agrees with the guard but omits the portability option.

**Repository actions and design depth:** The skill requires semantic settings to be explicit package inputs that are rejected when omitted, denies access to the author's workspace, separates the procedure from the comparison artifact, records assistance and declares capabilities. The sketch is concrete. The platform-difference row has no sketch or example.

**Worked example:** The record is fully filled: revision, both executors, rows, intended semantics, the hidden setting, the fresh default, the other dependencies listed as none, the capability, allowed differences, comparison and assistance. The failing case (4 versus 5) has a correct causal attribution supported by the fixture, because the only differing input is declared. The remediation package and new output are literal, and a missing-input probe and a transferred-answer probe follow. Rule 3 and failure mode 1 (a host that mounts the author's workspace) are never exercised.

**Three weakest passages:**

- `SKILL.md` Rules of thumb: "Don't count a different host as independent if it still reads undeclared files from the author's mounted workspace." - This rule has no reason clause, unlike its siblings, and no example probe.
- `SKILL.md` Rules of thumb: "Do require a newly produced result from the reconstructed procedure; copying the reference artifact establishes transfer, not an independent reconstruction." - Repeatability equally requires a fresh run rather than a reused output.
- `references/design-guide.md`: "Declare the required capability and test the supported reconstruction boundary." - The row names no capability record or check to make it concrete.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do package semantic defaults as inputs; an author's shell setting must not silently determine how an independent executor interprets the fixture. | repeatability | Partly | Held conditions also include semantic settings; the independent executor's interpretation is the replicability framing. |
| 2. Do require a newly produced result from the reconstructed procedure; copying the reference artifact establishes transfer, not an independent reconstruction. | repeatability | Transferable | A repeated run also must produce a new output rather than reuse the earlier artifact. |
| 3. Don't count a different host as independent if it still reads undeclared files from the author's mounted workspace. | portability | Specific | Independence from the author's private state is not a platform-adaptation question. |
| 4. Do expose setup assistance as part of the attempt record; private author repairs cannot support a claim that the published handoff was sufficient unaided. | repeatability | Specific | Whether the handoff was sufficient unaided has no counterpart in same-setup reruns. |

Transfer counts: 1 transferable; 1 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 5: one transferable rule, and Rule 3 lacks a reason and an example.

### 113 visibility

**Description and boundary:** Subject-scoped status with observation context for an audience is clearly distinct from inference, notification and permission design. The description has no Ask sentence; the guard is correct. The heuristic flags overlap with `self-descriptiveness` ("label pending work"), which the description does not name.

**Repository actions and design depth:** The skill gives a scoped query with verified actor scope, observed_at shown separately from render time, stale and unknown branches, a non-comparable-clock branch, revision-ordered selection, and separation of estimates from observed counts. The sketch is directly implementable and consumes, rather than decides, an access policy.

**Worked example:** The record is filled: audience, policy, workflow point, both clocks, budget (labeled illustrative), both sources, ordering, missing policy and carried state. The failing global-latest query returns export-birch, the remediated stale view is literal, and fresh, missing, estimate and terminal probes follow. Gaps:
- The ordering probe relies on "fern before leaf before bloom", but the record never names the initial revision `fern`.
- The terminal state is fresh only because it is 5 ms old at view time 200. Neither the record nor the design guide says whether a completed projection becomes "stale" under the 50 ms budget on a later reload. As written, the Freshness pattern would mark a finished export stale.

**Three weakest passages:**

- `SKILL.md` Rules of thumb: "Do keep the subject's terminal projection across page reloads unless a newer valid source revision changes it; rendering must not restart displayed export progress." - A terminal state that a newer revision can still change is self-contradictory, and "restart displayed export progress" is vague. The real rule is to select by declared revision order rather than arrival or reload order.
- `references/worked-example.md`: "The declared order is fern before leaf before bloom" - `fern` is never assigned as export-elm's initial revision in the record.
- `references/design-guide.md`: "if older_than_confirmed_freshness(row): return visible_stale(...)" - It has no terminal-state branch, so a completed export becomes "stale" once the budget passes.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do bind the view to the stakeholder's requested subject; the newest job anywhere is not a substitute for that subject's status. | accessibility-access-control | Partly | A cross-subject read is also an authorization concern, but showing the wrong subject's status is wrong even under permitted access. |
| 2. Do show when the state was observed, not merely when the page rendered; a fresh page can contain an old observation. | self-descriptiveness | Specific | Observation age as a visible status attribute is the visibility acceptance question. |
| 3. Do keep the subject's terminal projection across page reloads unless a newer valid source revision changes it; rendering must not restart displayed export progress. | observability | Partly | Ordering-by-boundary is shared; reload-stable presentation is the visibility framing. |
| 4. Do show missing status data as unknown, distinct from every real state; rendering an absent projection as queued reports something that was never observed. | observability | Transferable | Observability's Ambiguity pattern and Rule 4 require the same unknown-not-real-state behavior. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:2, 10:2 = **19/20**.
- Item 5: one transferable rule, and Rule 3 is internally contradictory.

## Cross-skill counts, evidence and limitations

- **Rubric totals:** 009 18, 030 19, 033 19, 064 18, 070 19, 071 19, 084 19, 113 19. All are at or above 17 with no zeros.
- **Transfer test:** 32 rules reviewed, with 8 transferable, 13 partly and 11 specific. Every skill has exactly 4 rules, the contract minimum. Done-list counts are 7 or 8 and failure-mode counts are 4 or 5.
- **Workflow:** every step in all eight skills has an imperative instruction and an If/then decision. Every Clarify step reads code and docs before specifying, and every Specify step proposes labeled illustrative defaults with "confirm with the user/stakeholder".
- **Self-routing pairs:** the eval near-misses for this batch are mutually consistent; each near-miss route prompt is another batch member's should-trigger route prompt. That makes the evals internally coherent, but they test only in-batch pairs. The analyzability/traceability collision is not covered by any eval case.
- **Limits:** no runtime, production or stakeholder exercise was performed, and the worked examples remain synthetic. Transfer verdicts, routing ties and depth judgments are reviewer judgments, not model routing measurements.

## Fix list

1. **must-fix** - 009 analyzability, `SKILL.md` description, "what breaks if we remove this field" with an exclusion clause naming only debuggability and observability.
   - Defect: routing collision with traceability's "what breaks if we delete this function"; the nearest-sibling ambiguity is not stated in the description, as the contract requires.
   - Fix: replace the "Not for" clause with "Not for localizing one failing execution (see debuggability), adding runtime signals (see observability), or following versioned artifact links (see traceability)." (334 characters total, measured).
   - Optionally add `modifiability` to Use when / Don't use when: "Route estimating the edit surface of one code change to `modifiability`."
   - Do not change the frozen routing_question without user authorization; record the missing traceability option as a known limit.
2. **must-fix** - 071 operability, `SKILL.md` description, "For operator trouble, Ask the user: whole task, single command, or support case?"
   - Defect: contradicts the Clarify guard ("...or fleet-wide policy coordination?"), and its "support case" answer has no hand-off target in Use when / Don't use when.
   - Fix: delete that sentence, which takes the description to 271 characters, or replace it with "For operator trouble, Ask the user: whole task, single command, or fleet policy?"
   - Add to Use when / Don't use when: "- Route investigating a particular user's reported issue to `supportability`."
3. **must-fix** - 030 controllability, `references/worked-example.md` Missing-feedback probe, "The operator-facing result is unconfirmed, even if inspection later finds intake paused."
   - Defect: contradicts Verification's "worker-state inspection" as evidence, so it is not clear what confirms a transition.
   - Fix: replace with "The command result stays unconfirmed until applied feedback arrives, or until a worker-state inspection reports intake paused for incarnation moss with applied order 7 or later. A receipt alone never confirms it."
4. **should-fix** - 064 manageability, `SKILL.md` description, "Ask the user what fleet policy needs reconciliation."
   - Defect: dubious Ask label; it is not a sibling boundary and uses 51 characters.
   - Fix: delete the sentence (281 characters measured). Optionally replace it with "For one node, Ask the user: fleet policy, one command, or one task?"
5. **should-fix** - 009 analyzability, `SKILL.md` Rules of thumb, rules 1-3 (all transferable).
   - Fix: delete rule 3, which Verification's "Inspect runtime configuration for consumers omitted from static imports" already covers.
   - Fold rule 1's co-location point into Verification.
   - Add two analyzability-specific rules:
     - "Do keep at least two candidate explanations for a failure class until a check whose predicted outcomes differ has been run; a single matching story is not a diagnosis."
     - "Do report an impact list as bounded by the inspected repository and configuration; a consumer outside that boundary is an open edge, not an unaffected one."
   - Keep rule 2 only if it is reframed as change meaning across adapters, distinct from edit effort.
6. **should-fix** - 009 analyzability, `references/design-guide.md`, "Repair the violated contract or introduce a reviewed adapter."
   - Fix: replace with a two-row decision. If one consumer's contract is wrong and the other consumers rely on the producer's field, repair that consumer. If several consumers need different shapes of the same value, add an adapter and verify each consumer's input through it.
7. **should-fix** - 030 controllability, `references/worked-example.md` after table.
   - Fix: add the row "| job-next claimed | order 8, running | running | job-next active |" to observe the resume effect.
   - Add an authorization probe: "operator-elm sends command-pause to worker-birch; the result is denied, birch intake stays running, and the denial is kept in the command ledger."
8. **should-fix** - 030 controllability, `SKILL.md` description, "Not for status display (see visibility)".
   - Fix: replace with "Not for read-only state inference (see observability), ..." to match the map (315 characters measured). Add a Use when / Don't use when bullet: "Route inferring current state without changing it to `observability`."
9. **should-fix** - 033 debuggability, `SKILL.md` Rules of thumb rule 2, "Don't suppress the exception and call the execution understood..."
   - Fix: replace with "Don't accept a fix because the failing input now passes; re-capture the candidate at the localized boundary and confirm it changed as predicted, since a downstream fallback can pass the input without touching the divergence."
10. **should-fix** - 033 debuggability, `references/worked-example.md` record, "Captured location | conversion call after first-equals selection".
    - Fix: add a revision-mapping line, such as "Captured location | selector-fern build, conversion call; the checked-out source is selector-moss, so resolve the selector-fern build before attributing the line." This demonstrates Rule 3 and done item 5.
11. **should-fix** - 064 manageability, `SKILL.md` Rules of thumb rule 3 (transferable to controllability).
    - Fix: rewrite as "Do evaluate a newly admitted or replacement target against current inventory membership and assignment rules before counting it toward fleet convergence; membership, not a reused name, decides which base policy and exceptions apply."
12. **should-fix** - 064 manageability, `references/worked-example.md`, the retirement probe under "## Requirement example".
    - Fix: move it to a new "## Retirement probe" section before the requirement, and add a ledger row: "cedar/root | retired in inventory-sprout | none | retired (history: unresolved in inventory-fern)".
13. **should-fix** - 070 observability, `references/worked-example.md` remediation table.
    - Fix: add a first row "| 9 | ash / absent | queued | queue-fern; artifact absent |" and the inference line "At sequence 9, infer queued and unclaimed."
14. **should-fix** - 070 observability, `SKILL.md` Rules of thumb rule 4 ("Don't read the absence of an error event as success...", transferable to visibility).
    - Fix: move it to Verification, beside "inspect the actual committed output before inferring completion".
    - Replace it with "Do keep a wait-phase signal separate from its cause; a waiting-on-dependency event states the worker's phase, and a reason needs a signal emitted at the dependency boundary."
15. **should-fix** - 070 observability, `SKILL.md` Done checklist, "Review collection loss, field exposure, and retention."
    - Fix: replace with "Record collection loss, exposed fields, and retention against existing policy, and flag any field or period outside it."
16. **should-fix** - 071 operability, `references/worked-example.md`, "Emit resume context identifying that state and the remaining Birch/Cedar work."
    - Fix: add a literal record: "target = export-elm; observed_owner = none active; committed = [chunk-ash]; staging = chunk-birch uncommitted; next_action = discard verified staging, generate chunk-birch then chunk-cedar."
17. **should-fix** - 084 replicability, `SKILL.md` Rules of thumb rule 2 (transferable to repeatability).
    - Fix: replace with "Do have the independent executor obtain every input through the declared package or an authorized source, and record each source; an input passed privately makes the handoff insufficient even when the result matches."
18. **should-fix** - 084 replicability, `SKILL.md` rule 3 and `references/worked-example.md`.
    - Fix: add the reason clause "...; such a run still depends on author-private state."
    - Add a probe: "Bramble runs on another host with Aster's workspace mounted; the procedure reads include_adjustments from Aster's profile and returns 4. Classify the attempt as not independent and keep it in the attempt record."
19. **should-fix** - 113 visibility, `SKILL.md` Rules of thumb rule 3, "Do keep the subject's terminal projection across page reloads unless a newer valid source revision changes it..."
    - Fix: replace with "Do select the displayed projection by the source's declared revision order, not by arrival or reload order; a late older revision must not replace a newer terminal state."
20. **should-fix** - 113 visibility, `SKILL.md` Rules of thumb rule 4 (transferable to observability).
    - Fix: reframe as "Do give no-record and query-failure their own visible labels, distinct from every real state and from each other; the audience must tell 'nothing observed' from 'could not read'."
21. **should-fix** - 113 visibility, `references/worked-example.md` record, "Requested source | export-elm, team-fern, writing, ...".
    - Fix: insert "revision fern," so that "fern before leaf before bloom" refers to a declared value.
22. **should-fix** - 113 visibility, `references/design-guide.md` sketch and `references/worked-example.md` terminal probe.
    - Defect: there is no terminal-state freshness rule, so a completed export turns "stale" after the budget passes.
    - Fix: add the branch "if row.state is terminal: return visible_terminal(subject, row.state, row.observed_at)" before the freshness check, labeled as a proposed rule to confirm with the user/stakeholder. In the example, add "At view time 300 ms, bloom still shows completed at 195 ms, without a stale marker."
23. **note** - 033 debuggability, 070 observability and 084 replicability descriptions: the Ask sentences ("For a wrong value alone, Ask the user: ...", "Ask the user if inference vs status display is unclear.", "Ask the user if reconstruction vs ordinary reruns is unclear.") agree with their guards but repeat them. They are not dubious. Remove them only if the repository decides descriptions should carry no clarifying questions. Removing debuggability's would free about 85 characters of a 345-character description.
24. **note** - 070 observability eval should_trigger[3], "infer why the running system produced no result": this is in tension with Report's "do not promote it to an untested explanation of why". The prompt is frozen, so leave it, and record the tension in the review limits.
25. **note** - 071 operability, Rules of thumb 2 and 4 overlap each other and Workflow step 3. If one is merged, add a specific replacement so the count stays at least 4, for example: "Do make the exit check inspect published content against the task's declared outcome, not the manifest alone."
26. **note** - All eight skills have exactly four rules. Add a fifth only where a genuinely specific acceptance question exists; do not pad.

Counts: 3 must-fix, 19 should-fix, 4 notes.

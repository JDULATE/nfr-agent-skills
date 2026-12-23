# Batch 14 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 14 in nfr-list.json (019 compatibility, 038 distributivity, 056 integratability, 058 interoperability, 083 replaceability, 093 standardizability-standardization-standard), every file under each skill's references/, and the matching evals/NNN-slug.json. The authoring guide (CONTRIBUTING.md), rubric, disambiguation map and allowlist provide the contract; reviews/batch-9-audit.md was used only as a format model. No other review file was read as evidence. The audited text is the current working tree, which contains uncommitted edits adding the Clarify sibling-boundary guard and description rewrites. This is an agent review, not an independent human or blinded evaluation. No skill, eval, catalogue, index, validator or threshold was changed.

- **Descriptions omit a sibling that the skill's own routing_question offers.** In every batch-14 description, the Not-for clause names only one sibling, while each guard question offers two. Missing: Compatibility (`replaceability`), Distributivity (`expandability`; `interoperability` is also routed in the body), Integratability (`installability`), Interoperability (`compatibility`), Replaceability (`wrappability`), Standardizability (`uniformity`). Characters that could carry the second pointer are spent on a description-level "Ask the user: ..." clause in five of the six. CONTRIBUTING.md notes that hosts "have no separate 'ask' choice", so that clause does nothing at routing time. Integratability's clause also offers "joined behavior", which matches no sibling in its guard or Use when.
- **Distributivity's Clarify guard hands off to a sibling that its list does not contain.** The guard offers "admitting extra resources into a deployment" and hands off to "a sibling in Use when / Don't use when"; Use when routes only `scalability` and `interoperability`. `expandability` appears only in the Definition. The eval near-miss for this answer is `expandability`.
- **Every Specify step states the question limit twice.** Each skill has a skill-specific "ask at most three (grouped) questions ..." sentence followed by the shared "State every assumption ... ask at most three questions ..." sentence. Compatibility and Integratability's Clarify steps also repeat the guard's question as a second "Ask the user whether ..." instruction. `scripts/add_workflow_guards.py` re-adds the shared sentence when no equivalent wording exists, so fixes must keep that sentence and fold the topic list into it or beside it.
- **Worked examples are strong and literal.** All six have filled input tables, literal before-state outputs, after-state outputs and at least one negative probe. The gaps are branches promised in the description or Use when without an example: Compatibility's dependency conflicts, Interoperability's queued-versus-completed failing case (the "before" case already responds `applied`), and Replaceability's write migration. Standardizability's selection rationale does not distinguish the chosen vocabulary from the candidates, and Distributivity leaves the refused job's disposition unspecified.
- **Rules of thumb are mostly specific.** Interoperability, Replaceability and Standardizability have no fully transferable bullet. Compatibility's uninstall-ownership rule duplicates Installability's. Distributivity's effect-boundary fencing rule matches Mobility's handoff fencing. Integratability's internals-versus-adapter rule matches Portability's adaptation-surface rule.
- **No invented standards or unlabeled numbers were found.** Compatibility (id 19) is permitted to cite ISO/IEC 25010 generically and Interoperability (58) likewise; neither cites it. Standardizability correctly forbids presenting a local decision as an external standard. Id 93 has no allowlist entry, and its description's "or standard to adopt" invites external-standard selection that the body does not handle.

## Structure and description measurements

Measured with a script: line counts include blank lines; body excludes frontmatter; combined is the full SKILL.md plus all reference files. Description characters are the folded scalar after whitespace normalization (matches `scripts/validate_skills.py`, limit 350). Counts are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 019 compatibility | 236 | 121 / 126 | design-guide.md: 36; worked-example.md: 83 | 245 | 4 / 7 / 4 |
| 038 distributivity | 283 | 121 / 126 | design-guide.md: 38; worked-example.md: 75 | 239 | 4 / 7 / 5 |
| 056 integratability | 277 | 124 / 129 | design-guide.md: 35; worked-example.md: 74 | 238 | 4 / 8 / 4 |
| 058 interoperability | 268 | 123 / 128 | design-guide.md: 35; worked-example.md: 80 | 243 | 4 / 7 / 4 |
| 083 replaceability | 289 | 123 / 128 | design-guide.md: 36; worked-example.md: 71 | 235 | 4 / 7 / 5 |
| 093 standardizability-standardization-standard | 286 | 123 / 128 | design-guide.md: 38; worked-example.md: 67 | 233 | 4 / 7 / 4 |

`python scripts/validate_skills.py --only 55,62,67,69,73,104,19,38,56,58,83,93`: 12 checked, 0 errors. All six have four rules and four-column design guides (evidence / intervention / trade-off / verify). Every description has 61-114 characters of headroom, which is enough for the missing sibling pointer once the ask clause is removed.

## Per-skill findings

Transferable means the entire bullet could serve the named sibling unchanged. Partly means the technique transfers but the acceptance framing needs alteration. Specific means that sibling has a different acceptance question. Judgments use the repository's local conventions.

### 019 compatibility

**Description and boundary:** Triggers are natural ("these tools overwrite each other", "installing one breaks the other"). The Not-for clause names only interoperability, although Definition, Use when and the guard all separate `replaceability`.

**Repository actions and design depth:** Component-scoped settings keys with legacy migration, per-consumer dependency resolution, ownership-filtered cleanup, and explicit exclusive-resource restrictions are concrete code/config changes. The namespace sketch has runnable-style assertions. The dependency and exclusive-resource rows have no example.

**Worked example:** Excellent for the settings branch: standalone controls, failing combined runs in both orders with literal state, after state including a preference update and removal, and a broken-remover negative. The causal claim is properly scoped ("establishing the collision within this dictionary model"). The dependency branch is explicitly excluded, although Use when promises "shared names, files, dependencies, or settings".

**Three weakest passages:**

- `SKILL.md` description: "Not for exchanging meaningful data (see interoperability)." - It omits `replaceability`, the guard's third option, while 114 characters of headroom remain.
- `references/worked-example.md`: "| Exclusions | no dependency-resolution or operating-system compatibility claim |" - The dependency-conflict branch (Use when, Rule 3, design row 2) has no example.
- `SKILL.md` Clarify: "If "works together" is the only request, then Ask the user whether it means coexistence, information exchange, or replacement." - This repeats the guard question that opens the same step.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Give co-resident components separate writable names unless the shared resource has an explicit joint-ownership contract; an accidental last writer must not determine which component's settings survive. | installability | Specific | Installability owns one application's lifecycle; last-writer interference between co-resident components is a coexistence question. |
| 2. Keep a neighbor's uninstall list inside its ownership boundary; a shared-host cleanup that removes the survivor's resource violates coexistence even if reinstalling the survivor repairs it. | installability | Transferable | It duplicates Installability's "Do remove from an explicit ownership record, not by deleting a convenient parent directory". |
| 3. Check dependency selection from each co-resident consumer's context; validating only the host's chosen dependency can hide one neighbor replacing another's needs. | integratability | Specific | Integratability counts assembly effort; per-consumer resolution under co-residence is interference. |
| 4. Treat a lock that forces components to take turns as a restricted combination, not evidence that both protected concurrent operations remain available. | distributivity | Specific | Exclusive owner assignment there is the goal; here forced turn-taking is a reported restriction. |

Transfer counts: 1 transferable; 0 partly; 3 specific.

**Rubric (17/20):** 1 Description = 1 (replaceability pointer missing); 5 Rules = 1 (uninstall rule duplicates Installability); 9 Concise = 1 (repeated guard question in Clarify; question limit stated twice in Specify). All other items 2.

### 038 distributivity

**Description and boundary:** Triggers are natural ("assign key ranges", "prevent duplicate owners"). The Not-for clause names only scalability. The ask clause matches the guard, but `expandability` (guard option) and `interoperability` (body route) are absent from the description, and expandability is absent from Use when as well.

**Repository actions and design depth:** Strong. Serialized authority-and-effect check, quiesce/copy/activate stages with a visible paused state, eligibility filtering before balancing, and replica-versus-owner roles. The sketch is specific and correctly warns that there must be no gap between validation and commit. Partition behavior is honestly withheld.

**Worked example:** Filled (unit, nodes, revisions, source/target state, protected effect, boundary, policies). The failing implementation is literal, there is a stage-by-stage remediation trace, and the failing checkpoint branch has literal state. Two defects: the refused delayed job Kestrel is never dispositioned, and the eligibility control's "owner remains absent" contradicts the filled initial owner east.

**Three weakest passages:**

- `SKILL.md` Use when: "- Route demand-versus-resource growth to `scalability`." - The only growth route. The guard's "admitting extra resources into a deployment" answer names `expandability`, which is not in this list, so the handoff cannot be executed as written.
- `references/worked-example.md`: "Placement rejects north before copying; owner remains absent in paused state." - It does not say which move or stage this starts from; the filled initial authority is owner east, active, so "absent" is unexplained carried state.
- `references/worked-example.md`: "| Activate | west/birch active | east/amber retries Kestrel | stale-owner; completed remains {Juno} |" - Refusal is correct, but whether Kestrel is re-routed to west, returned to the producer or lost is unfilled. That is a business-visible outcome of the placement change.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Distinguish a replica's possession of shard data from authority to apply shard effects; copying the data must not silently create another active owner. | availability | Specific | Availability accepts redundant copies for uptime; the effect-authority split is a placement question. |
| 2. Enforce assignment revision at the effect boundary, not solely in the router; a stale worker must not retain authority merely because its message was routed earlier. | mobility | Transferable | Mobility's "keeping both paths connected does not authorize both to advance the task" is the same stale-owner fencing acceptance with a different noun. |
| 3. Keep the movement state explicit between source quiescence and target activation; an entry in the desired placement map is not proof the target owns complete state. | replaceability | Partly | Cutover gates on evidence transfer; complete-state ownership of a shard is distribution framing. |
| 4. Derive placement from declared node eligibility before balancing assignments; equal shard counts do not justify placing a restricted shard on an ineligible node. | scalability | Specific | Scalability measures growth; eligibility-before-balance is an allocation rule. |

Transfer counts: 1 transferable; 1 partly; 2 specific.

**Rubric (16/20, below the 17 threshold):** 1 Description = 1 (expandability/interoperability pointers missing; ask clause instead); 3 Workflow = 1 (guard handoff target missing from its list); 5 Rules = 1 (fencing rule transfers to Mobility); 9 Concise = 1 (question limit stated twice). All other items 2. Fix-list items 2, 3 and 9 restore at least 17.

### 056 integratability

**Description and boundary:** Triggers ("reduce adapter glue", "assign glue-code ownership") are plausible. The ask clause's third option, "joined behavior", matches nothing in the guard, which offers "setup of an already packaged deployment" (`installability`). Installability is absent from the Not-for clause.

**Repository actions and design depth:** Composition-root mapping, prerequisite validation before construction, published-seam adapters, and an edit/task ledger are concrete. The sketch is directly implementable. The design guide honestly declines to treat file counts as an effort measure.

**Worked example:** Filled interfaces, config, queue/worker state, allowed edits, owner and connected result. Literal before failure, ledger, literal after state and a missing-prerequisite negative. The before error string `missing:inbox_address` and the after `MissingPrerequisite("jobs_address")` use different result shapes. The external-registration and waiting-dependency branches (Rules 2 and 4, design row 4) are explicitly absent.

**Three weakest passages:**

- `SKILL.md` description: "For connection work, Ask the user: assembly effort, exchange meaning, or joined behavior?" - "joined behavior" names no sibling. The guard's installability option is missing. A routing-time ask cannot execute.
- `references/worked-example.md`: "No external registration or waiting dependency occurred in this fixture." - Rule 2 ("Charge a missing adapter or prerequisite to the integration ledger") and Rule 4 (manual registrations) are therefore unexemplified, although they are the skill's distinctive effort-accounting content.
- `SKILL.md` Clarify: "If the request is merely "connect them," then Ask the user whether assembly work, exchange behavior, or deployment setup is failing." - This repeats the guard question that opens the same step.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Keep environment-to-component bindings in the composition boundary; requiring each component to know its neighbor's deployment vocabulary expands assembly work. | configurability | Specific | Configurability concerns which settings users may change; where binding happens to bound assembly effort is integration-specific. |
| 2. Charge a missing adapter or prerequisite to the integration ledger even when its implementation belongs to another team; "provided elsewhere" is not supplied. | installability | Specific | Effort accounting across owners has no counterpart in setup on one target. |
| 3. Distinguish an adapter using public interfaces from edits to both components' internals; the latter changes the declared integration surface. | portability | Transferable | It is the same acceptance as Portability's "edits to domain calculations must be reported as additional migration surface". |
| 4. Keep the connected smoke path executable from the supplied prerequisites; undocumented manual registrations make the claimed assembly unreconstructable. | installability | Partly | Declared prerequisites are an installation concern too; reconstructing a multi-component assembly is integration framing. |

Transfer counts: 1 transferable; 1 partly; 2 specific.

**Rubric (16/20, below the 17 threshold):** 1 Description = 1 (mismatched ask option; installability pointer missing); 5 Rules = 1 (surface rule transfers to Portability); 6 Verification = 1 (the ledger/waiting checks central to the effort claim are not exercised in any example); 9 Concise = 1 (repeated guard question; question limit stated twice). All other items 2. Fix-list items 1, 6, 9 and 10 restore at least 17.

### 058 interoperability

**Description and boundary:** Triggers ("agree on units", "separate queued from completed") are natural and match the eval route prompts. The ask clause matches the guard. The Not-for clause omits `compatibility`, the guard's third option.

**Repository actions and design depth:** A unit-aware boundary adapter with refusal, a response-state mapping (accepted to pending, applied to completed), a supported-unit gate and presence-preserving serialization are concrete contract-code changes. The design guide correctly flags rounding and retry obligations as separate decisions.

**Worked example:** Filled contract with real arithmetic (2 packs x 6 = 12 items). Literal before state, literal after state including the queued interval, an unknown-unit negative and a missing-context control. However, the before case responds `applied` immediately, so the queued-misread-as-completed failure promised by the description has no failing case; queueing first appears in the remediation. Field-clearing semantics are honestly excluded.

**Three weakest passages:**

- `SKILL.md` description: "Not for assembly effort (see integratability)." - It omits `compatibility`, which the guard and Use when both route.
- `references/worked-example.md`: "Receiver state becomes pen=2 items and responds applied." - The failing case demonstrates only the unit defect. No before-state shows a caller displaying completed after an `accepted` response, which is the description's "separate queued from completed" trigger.
- `references/design-guide.md`: "| Empty and absent fields have distinct documented meanings |" - Rule 3 and this row have no example. The worked example's limits disclose this ("field-clearing semantics"), so it is honest but thin.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Carry the unit and conversion context across the exchange boundary; a numeric payload that parses successfully may still request a different domain amount. | integratability | Specific | Integratability can wire both sides correctly while meaning still differs; unit meaning is the exchange question. |
| 2. Map acknowledgements by the effect they promise, not by a generic success flag; queued acceptance must not become a completed business result at the caller. | replaceability | Specific | Replaceability preserves an existing caller contract; this rule defines what the exchanged response means. |
| 3. Distinguish absent, empty, and explicitly cleared fields when the participants assign different effects to them; normalizing them can change the exchanged intent. | standardizability-standardization-standard | Specific | Selecting field names does not decide presence semantics between participants. |
| 4. Refuse unsupported representations explicitly rather than silently interpreting them as the receiver's default; defaulting can fabricate agreement between peers. | transferability | Partly | Transferability's "record it as unmapped" is the same refusal discipline; agreement between live peers is exchange framing. |

Transfer counts: 0 transferable; 1 partly; 3 specific.

**Rubric (18/20):** 1 Description = 1 (compatibility pointer missing); 9 Concise = 1 (question limit stated twice). All other items 2.

### 083 replaceability

**Description and boundary:** Triggers ("retire this backend", "keep callers unchanged", "migrate its saved state") are natural. The ask clause matches the guard. The Not-for clause omits `wrappability`, the guard's third option.

**Repository actions and design depth:** An outcome-translating adapter that keeps faults distinct from misses, checked key conversion with collision detection, a dependency-removal retirement gate, and rollback gated on reverse readability. The sketch is concrete, and the warning "Do not catch every failure and convert it to Missing" is precise.

**Worked example:** Filled interface, old/new state, key mapping, hit/miss/fault inputs and protected outcomes. Two distinct broken adapters, a literal three-row after table with the old dependency absent, and a count-preserving broken-migration negative. Writes are disabled, so the "migrate its saved state" trigger is shown only as a one-record key mapping, and rollback after new writes is honestly left unverified. The reversal paragraph asserts a read path without showing its output.

**Three weakest passages:**

- `SKILL.md` description: "Not for coexistence alone (see compatibility)." - It omits `wrappability`, which the guard and Use when route.
- `references/worked-example.md`: "| New write scope | disabled in this read-only substitution fixture |" - Rule 4 and the "Retirement gate" reversal pattern depend on post-cutover writes, which are never exercised. This is honest but leaves the rollback-gating branch without an example.
- `references/worked-example.md`: "Because this fixture disables writes, its old dictionary snapshot can supply the old read path after stopping replacement reads." - This is a claimed reversal with no observed output (for example, old get(theme) giving Present(dark)).

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Preserve negative caller outcomes as well as successful values; replacing a missing-record result with an exception can break callers despite matching reads. | wrappability | Partly | A wrapper must also not change native outcomes; here the old implementation is gone, so the comparison baseline is the retired provider. |
| 2. Reconcile old state through the caller's operations, not only record counts; equal totals can conceal a replacement that no longer resolves existing keys. | transferability | Partly | Transferability's "inspect assets and links after recipient import rather than reading the export listing" is similar; existing-key caller reads are substitution framing. |
| 3. Exercise the replacement with the old dependency unavailable; a fallback to the old provider hides an incomplete substitution. | compatibility | Specific | Coexistence requires both present; retirement requires the old one absent. |
| 4. Gate rollback on the readability of post-cutover writes by the old component; retaining its executable does not make a reverse substitution possible. | installability | Partly | Installability's "Separate app-artifact rollback from unverified data-schema reversibility" is the same caution; readability by the retired component is substitution-specific. |

Transfer counts: 0 transferable; 3 partly; 1 specific.

**Rubric (18/20):** 1 Description = 1 (wrappability pointer missing); 9 Concise = 1 (question limit stated twice). All other items 2.

### 093 standardizability-standardization-standard

**Description and boundary:** Triggers ("adopt an event format", "agree on field names") are natural. The ask clause matches the guard. The Not-for clause omits `uniformity`. "Chooses a shared convention or standard to adopt" invites selecting an external published standard. The body handles only local conventions and forbids external citation without the allowlist, which has no entry for id 93, and there is no workflow branch for evaluating an existing external specification as a candidate.

**Repository actions and design depth:** Semantic conflict resolution before naming, a canonical emitter, a declared legacy translation, a scoped exception register with owner and condition, and a recorded approval state. The emitter/translator sketch is concrete. The skill correctly separates selection rationale from checker passes.

**Worked example:** Filled candidates, required concepts, selected vocabulary, authority, scope, legacy consumer, initial states, exception and collision rule. There is a literal before (B unrecognized), an after table per producer, and a concept-collision negative. The selection rationale is non-discriminating, and the rejected candidates' reasons, which Verification requires, are absent.

**Three weakest passages:**

- `references/worked-example.md`: "| Selection reason | separate event meaning from task identity with explicit local field definitions |" - Candidates A (event_name + job) and B (kind + task) already separate event meaning from identity, so the stated reason does not explain why the selected vocabulary beats either. Verification's "Record ... rejected candidates with reasons" is not demonstrated.
- `SKILL.md` description: "Not for checking already selected rules (see conformance)." - It omits `uniformity`, the guard's third option.
- `SKILL.md` description: "Chooses a shared convention or standard to adopt" - "standard" suggests choosing an external published standard, which the body neither supports nor permits citing.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Resolve semantic conflicts before declaring field names canonical; choosing a spelling cannot reconcile candidates that encode different concepts. | interoperability | Partly | Agreeing on meaning is Interoperability's core; here it is a precondition for selecting shared names. |
| 2. Give a selected convention an adoption scope and decision owner; a shared-looking schema copied between teams is not evidence of an agreed common contract. | uniformity | Specific | Uniformity checks peer consistency; selection authority and scope are adoption questions. |
| 3. Keep legacy mappings and exceptions attached to the adopted convention; silently leaving producers on different meanings defeats the adoption claim. | conformance | Partly | Conformance also records waivers against a rule; here the exception is part of the adoption claim's scope. |
| 4. Separate selection rationale from rule-check results; a passing checker cannot establish why this convention, rather than another, should be adopted. | conformance | Specific | This is the defining boundary between the pair. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric (18/20):** 1 Description = 1 (uniformity pointer missing; "or standard" overreach); 9 Concise = 1 (question limit stated twice). All other items 2. The non-discriminating rationale is a should-fix example defect that is not separately scored.

## Fix list

1. **056 integratability, `SKILL.md` description, "For connection work, Ask the user: assembly effort, exchange meaning, or joined behavior?"**. Defect: the routing-time ask offers a non-sibling ("joined behavior") and omits the guard's installability option. Severity: must-fix (misleading). Fix: replace it with "Not for exchange meaning (see interoperability) or setting up a packaged deployment (see installability)." and delete the old Not-for sentence. Run `python scripts/build_index.py`.
2. **038 distributivity, `SKILL.md` description, "For distribution requests, Ask the user: placement, capacity admission, or workload growth? Not for workload growth curves (see scalability)."**. Defect: routing-time ask; `expandability` and `interoperability` pointers missing. Severity: should-fix. Fix: "Not for workload growth curves (see scalability), admitting new capacity (see expandability), or message meaning between nodes (see interoperability)." Rebuild the index.
3. **038 distributivity, `SKILL.md` Use when / Don't use when**. Defect: the guard hands off "admitting extra resources" to a sibling in this list, but `expandability` is absent. Severity: must-fix (unexecutable handoff). Fix: add "- Route admitting new storage or compute so its capacity becomes allocatable to `expandability`." after the scalability bullet.
4. **038 distributivity, `references/worked-example.md` "Placement rejects north before copying; owner remains absent in paused state."**. Defect: carried state contradicts the filled initial owner (east, active). Severity: should-fix. Fix: state the starting stage, e.g. "Starting from the quiesced stage (cedar paused, east retired, no active owner), a proposed destination north is rejected before copying; cedar stays paused with completed {Juno}." Alternatively, starting from the initial state: "east/amber remains active owner."
5. **038 distributivity, `references/worked-example.md` Activate row "east/amber retries Kestrel | stale-owner"**. Defect: the refused job's disposition is unfilled. Severity: should-fix. Fix: add a fixture field "Refused-job policy | stale-owner refusals are returned to the router for re-dispatch to the current owner" and a Process row "west/birch applies Kestrel | applied; completed becomes {Juno, Lark, Kestrel}". Or state explicitly that Kestrel returns to its producer, with the resulting state.
6. **056 integratability, `references/worked-example.md` "No external registration or waiting dependency occurred in this fixture."**. Defect: Rules 2 and 4 and design row 4 (the skill's effort-accounting content) have no example; the effort claim in the eval route prompt ("show how much glue code the assembly takes") is not demonstrated. Severity: should-fix. Fix: add a short second case. The queue requires a registration step owned by another team; the ledger shows a row "Register queue-local | queue team | none (waiting) | blocked", construction returns `MissingPrerequisite("queue_registration")`, and the result is "assembly unreconstructed until the registration is a declared prerequisite". Also make the before string consistent: `MissingPrerequisite("inbox_address")`.
7. **019 compatibility, `SKILL.md` description, "Not for exchanging meaningful data (see interoperability)."**. Defect: omits `replaceability`. Severity: should-fix. Fix: "Not for exchanging meaningful data (see interoperability) or retiring one component for another (see replaceability)." Rebuild the index.
8. **058 interoperability, 083 replaceability and 093 standardizability, `SKILL.md` descriptions.** Defect: routing-time ask clauses ("For receiver complaints, Ask the user: wiring, interpretation, or coexistence?"; "For bare swaps, Ask the user: substitute the implementation, wrap the retained one, or coexist?"; "For standardization, Ask the user: choose a rule, enforce an existing rule, or align peers?"), and each omits the guard's other sibling. Severity: should-fix. Fix: delete each ask sentence and extend Not-for to "...(see integratability) or coexistence without exchange (see compatibility)."; "...(see compatibility) or adding an adapter around a retained implementation (see wrappability)."; "...(see conformance) or making peer interfaces consistent (see uniformity)." Rebuild the index.
9. **All six skills, `SKILL.md` Specify step: duplicate question limit.** Locations: 019 "For a practical fix, present that record and ask at most three questions: ..."; 038 "Ask at most three grouped questions about allocation, authority, and handoff constraints before designing reversible changes."; 056 "For a fix, ask at most three questions covering ..."; 058 "For a change request, ask at most three questions on ..."; 083 "Ask at most three grouped questions covering obligations, ..."; 093 "Ask at most three questions on shared meaning, decision authority, and adoption scope; ...". Defect: repetition of the following shared sentence. Severity: should-fix. Fix: keep the shared sentence ("State every assumption ... ask at most three questions ...") so `scripts/add_workflow_guards.py` stays idempotent, and rewrite each skill-specific sentence as a topic list without the limit, e.g. 038 "Cover allocation, authority, and handoff constraints in those questions." For 093, keep the clause "keep an unapproved proposal distinct from a binding convention."
10. **019 compatibility and 056 integratability, `SKILL.md` Clarify: repeated guard question.** Locations: "If "works together" is the only request, then Ask the user whether it means coexistence, information exchange, or replacement." and "If the request is merely "connect them," then Ask the user whether assembly work, exchange behavior, or deployment setup is failing." Defect: these duplicate the guard sentence that opens the step. Severity: should-fix. Fix: delete both sentences; the guard already covers them.
11. **058 interoperability, `references/worked-example.md` "Before" section.** Defect: no failing case for queued-read-as-completed, which is a description trigger. Severity: should-fix. Fix: add a second before case using the queueing receiver: "receiver response: accepted; allocated pen=0; old caller maps any non-error to completed; caller state order-elm=completed while the queue still holds the request." The remediation then shows pending.
12. **093 standardizability, `references/worked-example.md` "| Selection reason | ... |"**. Defect: the rationale does not distinguish the selected vocabulary from candidates A and B; rejected-candidate reasons are missing although Verification requires them. Severity: should-fix. Fix: fill a discriminating reason and a rejection row each, e.g. "A rejected: `job` collides with the scheduler's job-definition concept (see collision rule); B rejected: `started` does not name the subject type and `task` is not documented as an execution identity; selected: `task_started` plus `task_key` documented as execution identity."
13. **093 standardizability, `SKILL.md` description "Chooses a shared convention or standard to adopt"**. Defect: invites selecting an external standard, which the body neither supports nor permits citing (no allowlist entry for id 93). Severity: should-fix. Fix: either change it to "Chooses a shared local convention to adopt" or add one Workflow/Specify sentence: "If a candidate is an external published specification, record it as a candidate by its user-supplied name and source, Ask the user for the applicable version, and do not cite it in the skill output unless the allowlist permits it."
14. **019 compatibility, `references/worked-example.md` "| Exclusions | no dependency-resolution ... |"**. Defect: the dependency branch promised in Use when ("dependencies") and Rule 3 has no example. Severity: should-fix. Fix: add a short dependency case (for example, the preview-tool installer replaces a shared library revision used by report-tool; report-tool's protected operation fails under the host's single resolution; after per-consumer resolution both pass), or remove "dependencies" from Use when and drop Rule 3 to a Verification line.
15. **083 replaceability, `references/worked-example.md` "Reversal boundary".** Defect: the reversal read path is asserted without output. Severity: note. Fix: add `old get(theme) = Present(dark); old get(language) = Missing` from the unchanged snapshot, and keep the statement that post-write rollback is unverified.
16. **019 compatibility Rule 2, 038 distributivity Rule 2, 056 integratability Rule 3 (transfer-test failures).** Defect: each bullet is transferable to a sibling (installability, mobility, portability respectively). Severity: note. Fix: move each to Verification as a shared safeguard. Replace them, respectively, with a coexistence-specific rule (e.g. "Do test every supported install/update/remove order, because a pair that passes in one order can fail in the reverse"), a placement-specific rule (e.g. "Do decide the behavior while no owner can act (paused, refused, or old-owner-retained) before moving a shard"), and an integration-specific rule (e.g. "Do count waiting on another team's interface as integration work, not as zero-effort glue").

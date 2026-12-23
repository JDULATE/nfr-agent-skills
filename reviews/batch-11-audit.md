# Batch 11 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 11 in nfr-list.json (036 demonstrability, 051 formality, 066 measurability, 076 provability, 082 repeatability, 101 testability, 110 verifiability), every file under their `references/`, and the matching `evals/NNN-slug.json`. CONTRIBUTING.md, the quality rubric, the disambiguation map and the standards allowlist provide the contract; batch-9-audit.md was used only as a format model. No other review file was read as evidence. The audited text is the current working tree, which contains uncommitted SKILL.md edits relative to the last commit; findings apply to that text. This is an agent review, not an independent human or blinded evaluation. No skill, catalogue, index, validator or threshold was changed.

- **The worked examples are filled, and their arithmetic checks out.** Every example has a filled record, a failing "before" with literal outputs, a remediation with "after" outputs and a stated limit, as the contract requires. Recomputed independently: Measurability's before mean (1300 + 1.1) / 2 = 650.55 and after values 800, 600 and mean 700 ms; Provability's 4 - 7 = -3 counterexample and the three post-fix traces; Testability's endpoint case (clock 120 with `>=` gives timed_out; the `>` control gives completed); Repeatability's counter sequence 40/41/42 giving inv-41/42/43; Verifiability's four rehearsal verdicts against its verdict sketch. All match. This batch is materially stronger than batch 5.
- **Clarify guards are correct and all hand-off targets exist.** Every sibling offered by each routing question is listed in that skill's Use when / Don't use when, and matches the eval near-miss siblings. Minor gap: Verifiability's description routes `measurability`, but its guard does not offer it.
- **Three description "Ask the user" sentences are weak or misleading.** Measurability's "Ask the user which property needs measuring." states no sibling ambiguity, and would fire even when the property is given ("define queue-delay units"). Verifiability's "Ask the user: feasible check, test controls, proof, or existing-result review?" offers "existing-result review", which maps to no pointed sibling. Formality's "notation precision vs explanation clarity" names a boundary (`comprehensibility`) that its Not-for clause omits.
- **One workflow default is unconditional and domain-specific.** Provability's Specify step proposes "a sequential mathematical-integer reservation model and a nonnegative-balance invariant" whenever scope is absent, for any proof request. That is the worked example's domain leaking into the generic workflow. Measurability does the same thing conditionally ("For queue delay, ..."), which is acceptable but still example-shaped.
- **Internal inconsistencies in references.** Repeatability's design-guide sketch restores `next_id=40`, while the example's counter is "last issued invoice number 40" and produces inv-41. Formality labels six of twelve state/event pairs "the complete case set". Verifiability's verdict sketch reads `dispatched_job_ids` but its own text and example use `dispatch_log`.
- **Rules are at the 4-bullet floor with a uniform shape.** All seven skills have exactly 4 rules; done/failure counts are 7-8 and 4-5. Of 28 rules, 3 are transferable, 12 partly, 13 specific. Testability's rules 1 and 4 both say "inject the clock instead of sleeping", so one of its four rules is redundant.

## Structure and description measurements

Measured with a script over the working tree. Line counts include blank lines; body excludes frontmatter; combined is the full SKILL.md plus all its references. Description characters are counted after folding the block scalar into one line. These are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 036 demonstrability | 349 | 121 / 126 | design-guide.md: 37; worked-example.md: 81 | 244 | 4 / 7 / 4 |
| 051 formality | 314 | 120 / 125 | design-guide.md: 37; worked-example.md: 80 | 242 | 4 / 7 / 4 |
| 066 measurability | 327 | 133 / 138 | design-guide.md: 40; worked-example.md: 76 | 254 | 4 / 8 / 5 |
| 076 provability | 298 | 124 / 129 | design-guide.md: 41; worked-example.md: 80 | 250 | 4 / 8 / 5 |
| 082 repeatability | 342 | 127 / 132 | design-guide.md: 37; worked-example.md: 74 | 243 | 4 / 8 / 5 |
| 101 testability | 336 | 132 / 137 | design-guide.md: 36; worked-example.md: 78 | 251 | 4 / 8 / 5 |
| 110 verifiability | 350 | 131 / 136 | design-guide.md: 46; worked-example.md: 75 | 257 | 4 / 8 / 5 |

All descriptions are within 60-350 characters (Verifiability at the limit). Design guides are decision tables (observed evidence -> intervention and trade-off -> how to verify) with 4-5 rows and a pseudocode sketch each, within the 80-line design-guide limit. Combined footprints are 242-257 lines, inside the 200-300 guideline. Validation of ids 36,51,66,76,82,101,110 reported 0 errors.

## Per-skill findings

Quotes join wrapped source lines with single spaces. Transferable means the whole bullet could serve the named sibling unchanged; Partly means the technique transfers but the acceptance framing would need changing; Specific means the sibling has a different acceptance question.

### 036 demonstrability

**Description and boundary:** Clear what/when, triggers, Ask sentence and Not-for pointers. The guard ("Does the audience need an inspectable demonstration, acceptance evidence, or a repeated run in the same setup?") is correct; `verifiability` and `repeatability` are both listed, and `provability` is routed as well.

**Repository actions and design depth:** Concrete: scene-bound read-only receipt, synthetic fixture loader and reset, visibly labeled simulation, contrasting refusal scene. The sketch is tool-agnostic pseudocode that an agent can translate into a fixture script. "replay command category" in the handoff list is vague.

**Worked example:** Fully filled scene record (scene/attempt/order ids, 24-credit total, initial and expected states, forbidden effect, reset, artifact). Before receipt (3 fields) and after receipt (8 fields) are literal, and the cause is correctly bounded: "No charge defect is established by this missing evidence." The contrasting paid scene is described in prose; its receipt is not shown as a literal block, and the post-reset replay receipt is asserted, not shown.

**Three weakest passages:**

- `SKILL.md` Rules: "a button animation cannot demonstrate that a declined payment created no charge." - Ties a general rule to the example's payment domain; the rule should be stated for any claimed consequence.
- `references/design-guide.md`: "inspection location, simulated boundary, reset behavior, and replay command category." - The handoff names a category rather than requiring the actual replay command or script path.
- `references/worked-example.md`: "Reset the synthetic records, rerun submit, and inspect a new receipt with that scene identity." - The replay evidence that the Verify step depends on is not shown.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do place the claimed consequence in the audience's view; a button animation cannot demonstrate that a declined payment created no charge. | verifiability | Partly | Evidence of the consequence rather than the response transfers; the audience-view framing is demonstration-specific. |
| 2. Do mark a simulated provider on the scene and its receipt; don't let a polished screen imply that the real provider participated. | testability | Partly | Keeping substituted-boundary results separate is shared; visible labeling for an audience is specific. |
| 3. Do present the triggering action before inspecting its consequence; a preloaded final screen cannot demonstrate the claimed action-to-result transition. | verifiability | Specific | Acceptance evidence need not be shown live; the shown transition is this skill's question. |
| 4. Do keep a failed showing's own receipt in the record; substituting a successful scene from another run cannot demonstrate the claimed scenario. | repeatability | Transferable | Repeatability equally forbids replacing a failed run with a later passing one. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=1, 6=2, 7=2, 8=2, 9=2, 10=2; total 19/20.
- 5: only one of four rules is specific, and one transfers unchanged.

### 051 formality

**Description and boundary:** Triggers are precise ("give states one meaning"). The Ask sentence contrasts "notation precision vs explanation clarity", but the Not-for clause names only `provability` and `verifiability`, not `comprehensibility`. The guard ("Do we need precise notation, a proof built from it, or a clearer explanation in ordinary language?") is correct and all three targets are listed in Use when.

**Repository actions and design depth:** Concrete: distinct terminal labels, declared missing-cell policy, endpoint conventions, edge/event/guard records, and a precision ladder that resists over-formalizing. An agent can edit enums, transition tables and spec text from this. The guide explicitly keeps rejection side effects as a separate decision.

**Worked example:** Filled interpretation record, two constructed conflicting readings, a remediation rule and a case table, with honest limits. But the table is labeled "the complete case set" and lists 6 of the 12 state/event pairs (4 states x 3 events); the missing six are covered only by the "any other" rule. The Specify default ("rejection meaning for unlisted transitions") chooses a semantic outcome, which the skill's own rule 3 asks the agent to surface; it is labeled and requires confirmation, so this is minor.

**Three weakest passages:**

- `references/worked-example.md`: "Now read the complete case set:" - Six of twelve pairs are listed; calling it complete contradicts the skill's own demand that omitted cases be explicit.
- `SKILL.md` description: "Ask the user if notation precision vs explanation clarity is unclear." - Raises the `comprehensibility` boundary without pointing to it.
- `SKILL.md` Specify: "a typed state vocabulary, explicit transition table, and rejection meaning for unlisted transitions" - Proposes a default semantic decision for omitted cases instead of presenting forbidden/allowed/unspecified as a choice.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do give every state label one declared meaning within its scope; don't let "done" mean both a terminal outcome and an operation still awaiting confirmation. | comprehensibility | Partly | One meaning per term also aids an explanation; declared scope and notation are formality's framing. |
| 2. Do distinguish an undefined expression from a false predicate; missing notation meaning must not silently become a valid refusal rule. | provability | Specific | Provability assumes a defined model; separating undefined from false is notation semantics. |
| 3. Do state whether an omitted transition is forbidden, allowed, or unspecified; a blank table cell must not acquire meaning only from a particular reader. | provability | Specific | A proof consumes a complete relation; deciding the omitted-case semantics is this skill's question. |
| 4. Do choose the least elaborate representation that resolves the identified interpretation conflict; stricter syntax without defined semantics adds ceremony. | comprehensibility | Specific | Choosing a level of formal representation is not a plain-language clarity decision. |

Transfer counts: 0 transferable; 1 partly; 3 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=2, 6=2, 7=2, 8=2, 9=2, 10=1; total 19/20.
- 10: the reference mislabels a partial case table as complete.

### 066 measurability

**Description and boundary:** The what ("units, boundaries, resolution") and the Not-for pointers are clear. The Ask sentence "Ask the user which property needs measuring." states no sibling ambiguity and is redundant when the trigger names the property. The guard ("Do we need a measurement procedure, an inference about runtime state, or an acceptance evidence plan?") is correct; `observability`, `verifiability` and the performance sibling are listed.

**Repository actions and design depth:** Strong: emit/locate an admission event, unit normalization with source-unit retention, pairing with a duplicate policy and an unresolved ledger, finer resolution or bounded values. The sketch's same-entity and same-clock requirements, and "Reject a negative interval for review instead of silently clipping it", are concrete code-level guidance.

**Worked example:** Fully filled: record, three-job event table with mixed units, a before calculation with exact wrong output, an after calculation, a coverage statement (2 of 3) and a cross-clock failing case. The arithmetic is correct. The diagnosis is correctly limited to definition errors.

**Three weakest passages:**

- `SKILL.md` description: "Ask the user which property needs measuring." - Not a disambiguating question; it fires even when the property is explicit.
- `SKILL.md` Specify: "For queue delay, propose paired admission/start events and milliseconds;" - The worked example's domain inside the generic workflow; acceptable only because it is conditional.
- `SKILL.md` Verification: "Keep incomplete work visible; excluding it from a completed-pair duration is not evidence that it had zero delay." - Repeats the Verify step ("unfinished work outside the completed-value summary") and the failure mode "Treating absent end events as completed work with zero duration"; the 14-line Verification section has several such restatements.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do name the observed construct precisely: creation-to-start job age is not admission-to-start queue residence merely because both are durations. | observability | Specific | Choosing the operational boundary of a measure is not inferring internal state. |
| 2. Don't turn ordered status labels into equally spaced quantities unless that spacing has a defined interpretation for the chosen measurement. | verifiability | Specific | Scale-type interpretation is a measurement-definition question. |
| 3. Do use a known expected reading to judge whether the instrument can measure the chosen property; failed calibration is a method gap, not a system diagnosis. | verifiability | Partly | A known-result rehearsal is shared with acceptance routes; instrument calibration framing is specific. |
| 4. Do keep measurement fitness separate from the property's acceptance threshold; defining a queue-delay measure does not select an acceptable queue-delay budget. | performance-efficiency-time-or-space-bounds | Partly | The boundary rule appears from both sides; the budget sibling must equally not infer a target from a metric definition. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=2, 6=2, 7=2, 8=2, 9=1, 10=2; total 19/20.
- 9: Verification restates Verify-step and failure-mode content; the description's Ask sentence adds nothing.

### 076 provability

**Description and boundary:** Clear; the Ask sentence ("all modeled cases or selected test evidence?") states the verifiability boundary. The guard ("Is a claim to be proved under assumptions, checked through selected evidence, or first expressed precisely?") is correct; all three targets are listed.

**Repository actions and design depth:** Good: establishment/preservation split, guard repair, premise ledger, explicit sequential-versus-interleaving and integer-versus-fixed-width scope, and treatment of bounded search as non-unbounded. An agent can add a guard and an argument document from this. Verification depends on proof tooling "only where the repository actually supports them" without saying what to do when none exists (a reviewed hand argument, as in the example).

**Worked example:** Fully filled proof record, counterexample (4, 7 -> -3), repaired guard, four post-fix traces including negative amount and zero balance, an induction argument and remaining obligations. Correct and honest; the best example in the batch.

**Three weakest passages:**

- `SKILL.md` Specify: "propose labeled illustrative defaults: a sequential mathematical-integer reservation model and a nonnegative-balance invariant;" - Unconditional; for a request to prove anything else (an ordering or authorization property), this default is wrong.
- `SKILL.md` Verification: "Use proof review, symbolic reasoning, model exploration, and theorem-checking categories only where the repository actually supports them." - No fallback when the repository supports none; the agent is not told that a written argument plus independent review is the minimum.
- `references/design-guide.md`: "| A tool reports no counterexample within a limit. | State the explored bounds and unresolved obligations." - Correct, but it does not say how to record the bound (domain sizes, depth) so a reader can check it.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do split invariant establishment from preservation; checking only transitions cannot prove that an allowed initial state already satisfies the proposition. | verifiability | Specific | Induction structure belongs to proof obligations, not selected acceptance evidence. |
| 2. Do discharge the rejected-action branch as well as the successful branch; an invariant proof must account for every modeled transition's next state. | verifiability | Partly | Rehearsing refusal outcomes is shared; discharging every branch is proof framing. |
| 3. Don't add a convenient premise merely to close an obligation; expose whether that premise is enforced by code, supplied by the environment, or still assumed. | immunity | Partly | Immunity also must not convert assumptions into unconditional claims; the obligation framing is specific. |
| 4. Do bind the theorem to its arithmetic and interleaving model; a sequential integer proof does not silently cover overflowing values or concurrent updates. | formality | Specific | Model-to-implementation correspondence is a proof-scope question, not notation precision. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric:** 1=2, 2=2, 3=1, 4=2, 5=2, 6=2, 7=2, 8=2, 9=2, 10=2; total 19/20.
- 3: the unconditional reservation default misdirects an agent on any other proof request.

### 082 repeatability

**Description and boundary:** Clear; the Ask sentence states the replicability boundary. The guard ("Is this a repeated run in the same setup, independent reconstruction, or bounds on service variation?") is correct; `replicability` and `predictability` are listed and `testability` is routed too.

**Repository actions and design depth:** Concrete: per-run initialization including counters, isolated namespaces or quiescence, explicit clock/random seams, multiplicity-preserving order-insensitive comparison, and carry-aware transition relations. The guide's "Reorder equivalent outputs and introduce a missing duplicate; only the first comparison should pass" is an executable negative check.

**Worked example:** Fully filled run contract, a before table (40/41/42 counters giving inv-41/42/43), an after table (all inv-41) and a failing comparison (total 20). It is correctly bounded: a condition mismatch, not intrinsic randomness. But the design-guide sketch contradicts it: `restore_fixture_state(rows=invoice_fixture, next_id=40)` would issue inv-40, while the example restores "last issued invoice number 40" and expects inv-41.

**Three weakest passages:**

- `references/design-guide.md`: "restore_fixture_state(rows=invoice_fixture, next_id=40)" - Counter semantics disagree with the example (last-issued 40 gives inv-41); an agent copying the sketch gets an off-by-one reset.
- `SKILL.md` Report: "If the run set is small or the setup differs from production, then report that limit" - "small" has no stated basis; the agent cannot tell when the condition applies.
- `SKILL.md` Rules: "Do fix the output comparison rule before rerunning; normalizing a difference after seeing it redefines which outputs count as the same result." - A shared predeclaration safeguard (repeated in Verification) rather than a repeatability-specific rule.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do define the reset boundary as part of the repeated procedure; matching fixture files do not make runs equivalent when a consumed counter carries invisibly. | replicability | Partly | A reconstruction also needs declared initial state; reset between reruns in one setup is the specific framing. |
| 2. Do preserve intentional cross-run state in the rerun contract; resetting it just to force matching outputs tests a different procedure. | replicability | Partly | Declared carry applies to reconstruction too, but successive-run carry is a same-setup question. |
| 3. Do name the executor and setup held across reruns; a fresh reconstruction by another team cannot establish this same-setup claim by substitution. | replicability | Specific | It states the boundary that separates the two skills. |
| 4. Do fix the output comparison rule before rerunning; normalizing a difference after seeing it redefines which outputs count as the same result. | replicability | Transferable | An agreed comparable result must equally be fixed before an independent reconstruction. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=1, 6=2, 7=2, 8=2, 9=2, 10=1; total 18/20.
- 5: one rule transfers unchanged and two only partly.
- 10: the design-guide sketch contradicts the worked example's counter semantics.

### 101 testability

**Description and boundary:** Clear triggers ("force the timeout branch", "inject a clock"); the Ask sentence states the debuggability boundary. The guard ("Are tests missing control and observation seams, an acceptance method, or a diagnosis of a particular failure?") is correct; `verifiability`, `debuggability` and `controllability` are listed.

**Repository actions and design depth:** The most directly code-actionable skill in the batch: construction-time injection of clock/transport/store, substituting the response boundary rather than the decision, semantic outcome observation, a negative-control altered predicate, and checks that public input cannot select the override. The construction sketch maps directly onto dependency injection in most languages.

**Worked example:** Fully filled behaviour record, a before harness that can only see completed, a remediation with literal decision code, a four-case table with transport call counts, a deliberately failing `>` control and a normal-path check. Correct and bounded ("not a production deadline defect").

**Three weakest passages:**

- `SKILL.md` Rules 4: "Do drive time-dependent branches through the injected clock or deadline input; sleeping until a real timeout makes the branch slow and nondeterministic to select." - Restates rule 1 ("Do inject time where dependencies are assembled"), so one of only four rules adds no new decision.
- `references/worked-example.md`: "reject or ignore unsupported test fields according to the existing public-input contract." - Leaves the decisive negative check undetermined; the example should pick the outcome its fixture expects.
- `SKILL.md` Verification: "Restore test-owned state and retain failed attempts and unfinished executions." - A shared safeguard sentence among otherwise testability-specific checks.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do inject time where dependencies are assembled; don't add a public request parameter that can bypass the expiry branch merely to help tests. | controllability | Specific | Test-only construction seams differ from live operator controls. |
| 2. Do substitute the external response boundary, not the decision whose correctness the test is intended to distinguish. | verifiability | Specific | Seam placement is a test-design question, not an acceptance-method choice. |
| 3. Do expose semantic outcomes that separate the targeted branches; asserting only "no exception" cannot distinguish a timeout refusal from successful completion. | verifiability | Partly | A discriminating acceptance gate is shared; exposing outcomes for tests is specific. |
| 4. Do drive time-dependent branches through the injected clock or deadline input; sleeping until a real timeout makes the branch slow and nondeterministic to select. | debuggability | Specific | Specific to test control, but redundant with rule 1 in this skill. |

Transfer counts: 0 transferable; 1 partly; 3 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=2, 6=2, 7=2, 8=2, 9=1, 10=2; total 19/20.
- 9: rules 1 and 4 are redundant.

### 110 verifiability

**Description and boundary:** Triggers are clear. The Ask sentence "feasible check, test controls, proof, or existing-result review?" offers "existing-result review", which is not a pointed sibling and is not described in the body. The guard ("Do we need an acceptance evidence method, test-control seams, or a proof for all modeled cases?") is correct and its targets are listed. It omits `measurability`, which the description and Use when route.

**Repository actions and design depth:** Concrete: adding the consequence to the evidence contract, a separate inconclusive path, feasibility rehearsal of inputs, and handing seam work and proof construction to siblings. The verdict sketch is executable pseudocode. The Specify "illustrative defaults" contain no concrete default (only "use the requested behavior's explicit success/refusal predicates").

**Worked example:** Fully filled acceptance record, literal defective artifacts, and a four-row rehearsal table whose verdicts agree with the sketch (fail, pass, inconclusive, outside claim scope), with case start states declared. Correctly bounded. The sketch's `evidence.dispatched_job_ids` does not match the `dispatch_log` artifact used everywhere else.

**Three weakest passages:**

- `SKILL.md` description: "Ask the user: feasible check, test controls, proof, or existing-result review?" - "existing-result review" routes nowhere, so the question can elicit an answer the skill cannot act on.
- `references/design-guide.md`: "if evidence.dispatched_job_ids contains evidence.job_id:" - The field name differs from `dispatch_log` used in the preceding checks and in the example.
- `SKILL.md` Specify: "use the requested behavior's explicit success/refusal predicates, select feasible evidence for those predicates, and leave an unstated deadline open;" - Labeled a default but proposes nothing concrete (for example, a pass/fail/inconclusive triple with a named artifact).

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do reject a coverage percentage as the verdict for a behavior requirement; executed lines do not supply that requirement's accepted outcome. | testability | Partly | Testability also rejects coverage as a target; the acceptance-verdict framing is specific. |
| 2. Do distinguish "the acceptance procedure can run" from "the requirement passed"; preparing a method must not close the product's acceptance decision. | demonstrability | Specific | The method-versus-attainment boundary is this skill's question. |
| 3. Do keep an unavailable acceptance input as a feasibility gap; replacing a required consequence with an easier proxy changes the requirement's evidence contract. | measurability | Partly | Measurability also labels a proxy; feasibility-gap framing is acceptance-specific. |
| 4. Do make a failed evidence capture an explicit inconclusive result; an acceptance run whose collection failed silently must not read as a pass. | testability | Transferable | A test harness whose observation failed must equally not report a pass. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1=1, 2=2, 3=2, 4=2, 5=1, 6=2, 7=2, 8=2, 9=2, 10=2; total 18/20.
- 1: the description's Ask sentence offers an option with no route.
- 5: one rule transfers unchanged and two only partly.

## Cross-skill counts and limitations

All 28 rules were reviewed: 3 transferable, 12 partly, 13 specific. These are editorial judgments, not empirical model evaluations. Rubric totals: Demonstrability 19, Formality 19, Measurability 19, Provability 19, Repeatability 18, Testability 19, Verifiability 18. All are at or above 17/20 with no zeros.

Every workflow step contains an imperative and an If/then decision; every Clarify step directs reading existing code/docs. All numeric fixture values are labeled illustrative with "confirm with the user/stakeholder"; Provability and Measurability explicitly state that zero and the 1000 conversion constant are definitions, not targets. No skill in this batch names an external standard, although ISO/IEC/IEEE 29148 is permitted for ids 36, 51, 66 and 110 and ISO/IEC 25010 for 101; omitting them is allowed. No proof tool, test runner or measurement was executed against a real system; arithmetic was recomputed by hand only.

## Fix list

1. **Provability, `SKILL.md` Specify, "propose labeled illustrative defaults: a sequential mathematical-integer reservation model and a nonnegative-balance invariant;"** - An unconditional, domain-specific default for every proof request. Severity: must-fix. Fix: replace with "propose labeled illustrative defaults: the smallest sequential model of the named state and transitions, mathematical (unbounded) values, and the user's proposition as an invariant; for a balance or reservation claim, see the reservation example. Confirm with the user/stakeholder before treating that model as sufficient."
2. **Measurability, description "Ask the user which property needs measuring."** - Not a sibling-boundary question. Severity: should-fix. Fix: replace with "Ask the user: measure definition or runtime diagnosis?" (description becomes 337 characters). Rebuild the index.
3. **Verifiability, description "Ask the user: feasible check, test controls, proof, or existing-result review?"** - Offers an unrouted option. Severity: should-fix. Fix: replace with "Ask the user: acceptance evidence, test seams, or a proof?" (330 characters). Rebuild the index.
4. **Formality, description** - The Ask sentence raises `comprehensibility`, but the Not-for clause omits it. Severity: should-fix. Fix: use "Ask the user: precise notation or clearer wording? Not for proving the stated property (see provability), choosing acceptance evidence (see verifiability), or clearer wording (see comprehensibility)." (337 characters). Rebuild the index.
5. **Repeatability, `references/design-guide.md`, "restore_fixture_state(rows=invoice_fixture, next_id=40)"** - Contradicts the example, where last-issued 40 gives inv-41. Severity: should-fix. Fix: change to `restore_fixture_state(rows=invoice_fixture, last_issued=40)` and add a line `require start.last_issued == 40` after `start = inspect_run_state()`.
6. **Formality, `references/worked-example.md`, "Now read the complete case set:"** - Six of twelve pairs listed. Severity: should-fix. Fix: either add the six missing rows (queued+finish, running+claim, cancelled+claim, cancelled+cancel, completed+claim, completed+finish, each "same state, rejected"), or change the label to "Now read the disputed and representative cases; every other pair follows the reject-and-preserve rule:".
7. **Verifiability, `references/design-guide.md`, "if evidence.dispatched_job_ids contains evidence.job_id:"** - Field-name mismatch with `dispatch_log`. Severity: should-fix. Fix: change to `if evidence.dispatch_log contains evidence.job_id:`.
8. **Testability, `SKILL.md` Rules 4** - Redundant with rule 1. Severity: should-fix. Fix: replace with "Don't assert incidental private call order; a test that fails on a harmless helper refactor while passing a wrong stored outcome observes the wrong thing." (This content is currently only in Verification and Failure modes.)
9. **Testability, `references/worked-example.md`, "reject or ignore unsupported test fields according to the existing public-input contract."** - The negative check is undetermined. Severity: should-fix. Fix: state the fixture's expected outcome, for example "A request carrying `clock=200` is rejected as an unknown field (fixture contract), and the handler's clock remains the constructed source." Keep the "ask the user for the real contract" caveat.
10. **Demonstrability, `SKILL.md` Rules 4** - Transfers unchanged to `repeatability`. Severity: should-fix. Fix: replace with "Do bind every receipt to its scene and attempt identity; a receipt that names no scene cannot show which showing produced the consequence." Move the failed-showing retention point into Verification, which already says "Retain failed showings".
11. **Repeatability, `SKILL.md` Rules 4** - A shared predeclaration safeguard that is already in Verification. Severity: should-fix. Fix: replace with "Don't score a rerun that started from a different recorded state as result variation; classify it as a condition mismatch and rerun after repair."
12. **Verifiability, `SKILL.md` Rules 4** - Transferable to `testability`. Severity: should-fix. Fix: reframe it on the verdict vocabulary: "Do give the acceptance rule three outcomes, pass, fail and inconclusive, and bind inconclusive to named missing artifacts; a two-valued gate turns absent evidence into a pass or a false failure."
13. **Verifiability, `SKILL.md` Specify defaults** - The proposed default is not concrete. Severity: should-fix. Fix: add "for example, pass when {consequence_artifact} shows {required_effect}, fail when it shows {forbidden_effect}, inconclusive when the artifact is absent".
14. **Demonstrability, `SKILL.md` Rules 1, "a button animation cannot demonstrate that a declined payment created no charge."** - Example-specific wording in a general rule. Severity: should-fix. Fix: "a success or refusal animation cannot demonstrate the state change or its absence that the claim depends on."
15. **Demonstrability, `references/worked-example.md`, contrasting scene and replay** - The paid-scene receipt and the post-reset replay receipt are prose only. Severity: should-fix. Fix: add both as literal `text` blocks in the same field format as the after receipt.
16. **Measurability, `SKILL.md` Verification** - Restates Verify-step and failure-mode content ("Keep incomplete work visible ..."). Severity: should-fix. Fix: delete the two-line "Keep incomplete work visible; ..." sentence and the final "A defined measure does not, by itself, diagnose why the measured value occurred." (already the scope of the Definition), and keep the calibration, clock-domain and unit checks.
17. **Provability, `SKILL.md` Verification, "only where the repository actually supports them."** - No fallback. Severity: should-fix. Fix: append "If none is supported, write the argument per obligation as in the reservation example and have it reviewed against the stated model; report it as a reviewed hand argument, not a machine-checked proof."
18. **Verifiability, Clarify guard** - Omits `measurability`, which the description routes. Severity: note. Fix: optionally extend the guard to "an acceptance evidence method, a measure definition, test-control seams, or a proof for all modeled cases?" and update `evals/110-verifiability.json` `routing_question` and the guard test together.
19. **Repeatability, `SKILL.md` Report, "If the run set is small"** - Undefined threshold. Severity: note. Fix: "If the run count is below the confirmed count, or only the illustrative count was used, ...".
20. **Formality and Testability worked examples** - A paragraph line sits directly above a table ("Now read the complete case set:" / "Use a fresh pending attempt-fern and empty outbox for every case."). Severity: note. Fix: insert a blank line before each table so all Markdown renderers start the table correctly.

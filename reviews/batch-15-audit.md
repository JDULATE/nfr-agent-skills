# Batch 15 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 15 in `nfr-list.json` (003 accuracy, 016 certainty, 020 completeness, 028 conformance, 029 consistency, 031 correctness), every file under their `references/` directories and their `evals/NNN-slug.json` files. The contract is CONTRIBUTING.md, the quality rubric, the disambiguation map and the standards allowlist. `reviews/batch-9-audit.md` was read only as a format model; no other review file was used as evidence. This is an agent review, not an independent human or blinded evaluation. No skill, eval, catalogue, index, validator or threshold was changed.

- **One instruction in Accuracy contradicts its own core safeguard.** The design guide says "Do not silently fit a more complex correction until it matches the same evaluation cases." Read literally, it tells the agent to tune a correction until it fits the held-out cases, the leakage that the Workflow, Rules of thumb, Done checklist and Failure modes all forbid. This is the only must-fix defect that changes what an agent would do in code.
- **Accuracy is narrower than its eval.** The body requires "the quantity, units, reference authority, and acceptable error model", and every example is numeric. But `evals/003-accuracy.json` routes "the extracted dates disagree with the reviewed source documents" to this skill. The skill gives no error model for categorical or textual fields, such as exact or normalized match, a per-field mismatch count, or how to treat formatting differences.
- **Certainty's fourth rule says the opposite of what it means.** "Keep confidence labels weaker than their evidence basis" tells the agent to under-claim every time. The intended rule is never to state a label stronger than its evidence.
- **Consistency has a one-way boundary with Uniformity.** Uniformity says "Not for ... value agreement (see consistency)", but Consistency never names uniformity. A request like "make these APIs consistent" (the uniformity near-miss prompt) has natural keyword pull toward Consistency and no handoff. The Consistency guard question also says "disagreeing at the same revision", while one of its own triggers is "the cache shows an older status", which is a cross-revision case the skill covers. An agent asking that question literally can hand off a valid stale-cache request.
- **Some branches have no worked example.** Completeness promises conditional membership (Rule 2, a design-guide row) but its fixture predicate is "every row in inventory amber". Conformance lists `not-applicable` and `exempted` result states, but its design sketch returns only a findings list and cannot produce `unknown`, `not-applicable` or `exempted`. Certainty fills "Allowed action" but never exercises it.
- **The Specify step repeats itself in all six skills.** Each Specify step has a skill-specific "ask at most three questions about ..." sentence followed by the shared guard "State every assumption ... ask at most three questions, and stop ...". The cause is `scripts/add_workflow_guards.py`: its equivalence check needs all three concepts in one sentence, so it appended the shared sentence. The fix is to merge the two sentences, which the script then treats as equivalent.
- **The structural shape is uniform.** All six skills have exactly 4 rules (the minimum of the 4-6 band), 7 or 8 done items and 4 or 5 failure modes. Combined footprints are 234-244 lines. Count similarity alone does not prove padding. The transfer test below finds 6 of 24 rules transferable.
- **No unsupported citations or unlabeled targets were found.** None of the six cites an external standard, although ISO/IEC 29148 or 25012 are permitted for several of them. Every numeric value (0.5 g, 10000 minor units, page capacity 2) is labeled illustrative and paired with "confirm with the user/stakeholder". The guard sentences match the eval routing questions, and `tests/test_routing_guard.py` passes.

## Structure and description measurements

Line counts include blank lines. Body excludes frontmatter. Combined is the full SKILL.md plus all reference files. These are authoring counts, not system targets. They were measured with a script that parses the folded description and counts the bullets under each heading.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 003 accuracy | 249 | 124 / 129 | design-guide.md: 38; worked-example.md: 77 | 244 | 4 / 7 / 5 |
| 016 certainty | 302 | 122 / 127 | design-guide.md: 36; worked-example.md: 71 | 234 | 4 / 7 / 4 |
| 020 completeness | 300 | 123 / 128 | design-guide.md: 33; worked-example.md: 76 | 237 | 4 / 7 / 4 |
| 028 conformance | 276 | 125 / 130 | design-guide.md: 36; worked-example.md: 77 | 243 | 4 / 7 / 5 |
| 029 consistency | 263 | 125 / 130 | design-guide.md: 38; worked-example.md: 73 | 241 | 4 / 8 / 4 |
| 031 correctness | 341 | 124 / 129 | design-guide.md: 37; worked-example.md: 77 | 243 | 4 / 7 / 5 |

All descriptions are within the 60-350 character limit. 031 is 9 characters below the cap, so boundary additions there need compensating cuts. Selected validation (`validate_skills.py --only` for these ids together with batch 16) reports 12 skills checked and 0 errors.

## Per-skill findings

Transferable means the whole bullet could serve the named sibling unchanged, including with a swapped noun. Partly means the technique transfers but the acceptance framing would need changing. Specific means the sibling has a different acceptance question. Rubric items follow `references/quality-rubric.md` (0-2 each).

### 003 accuracy

**Description and boundary:** "Reduces error against a reference" plus three numeric triggers and correctness/certainty pointers matches the map ("close enough to a defined reference under an explicit error model"). The triggers are all sensor, weight or rounding cases. The description does not cover extracted or categorical values, though the eval routes one here. The guard question correctly separates reference error, rule error and evidence uncertainty.

**Repository actions and design depth:** The skill supports real code changes: unit normalization before subtraction, a stored correction parameter scoped to conditions, comparison at retained precision with display rounding separated, and an indeterminate result when reference bounds span the threshold. The pseudocode `compare()` can be applied directly. The skill has no guidance for non-numeric fields or for drift over time. It explicitly declines to model a quantity-dependent error.

**Worked example:** The example is fully filled: unit, condition, reference revision, pairing, fitting and evaluation split, owner, initial offset, four raw/reference pairs. The arithmetic is correct (252.2 - 2 = 250.2, error +0.2; 301.8 - 2 = 299.8, error -0.2; 100.54 rounds to 100.5, which hides a 0.54 failure). It has a failing before state, a remediation and an after state. Causal language is careful ("does not establish why the instrument is offset"). The uncertainty branch is a knife edge: the interval gives errors 0.5-0.7 against a tolerance of "at most 0.5 g", so only one endpoint passes. The verdict depends entirely on the inclusive bound.

**Three weakest passages:**

- `references/design-guide.md`: "Do not silently fit a more complex correction until it matches the same evaluation cases." Read literally, this permits fitting to the evaluation cases, which contradicts the fitting/evaluation separation everywhere else.
- `SKILL.md`: "Require the quantity, units, reference authority, and acceptable error model." It assumes a numeric quantity with units. The eval positive about extracted dates against reviewed documents has no error model in the skill.
- `SKILL.md`: "compare unrounded paired values against the stakeholder's reference, with pass/fail left open until tolerance is confirmed". The no-target default is a procedure with no illustrative tolerance. The contract asks for a labeled default target, and the worked example has one (0.5 g) that the body never offers.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Diagnose an offset from paired reference differences, not from a desired display value; forcing a pleasing reading can move the result farther from the reference. | correctness | Specific | Correctness has no external reference to diagnose an offset against. |
| 2. Do not accept small signed mean error as small point error; opposite deviations can cancel even while individual readings exceed the agreed error tolerance. | measurability | Partly | Signed cancellation is a general aggregation safeguard. Accepting each point against a tolerance is the accuracy framing. |
| 3. Compare before display rounding; a value rounded onto the tolerance boundary must not hide an unrounded reference error outside that boundary. | correctness | Partly | A specified inclusive predicate checked on display-rounded values fails the same way. Tolerance against a reference is the accuracy-specific part. |
| 4. Keep reference uncertainty distinct from instrument error; an uncertain reference cannot justify claiming the device missed an exact value it never established. | certainty | Partly | Not over-claiming beyond the evidence is certainty's question. Its use in a reference-error comparison is accuracy's. |

Transfer counts: 0 transferable; 3 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 3 (1): the design-guide leakage sentence would mislead an agent, and nothing covers the non-numeric reference comparisons the eval routes here.
- Item 9 (1): the Specify step says "ask at most three questions" twice in adjacent sentences.

### 016 certainty

**Description and boundary:** Evidence support for a claim, the "Ask the user: evidence support, value error, or proof?" clause, and the accuracy/provability pointers match the map's request to "Ask the user how confidence is established". Trustability is routed in the body but not named in the description. That is acceptable, because the description's Ask clause already covers the ambiguous prompt.

**Repository actions and design depth:** The skill supports replacing a confirmed default with explicit states, matching claim type as well as subject, carrying a conflict state with sources, and storing the policy/evidence revision with cached labels. Its `qualify()` sketch can be applied directly. It correctly refuses to invent percentages. Allowed actions per state are named in the Specify step but never designed: there is no sketch of gating a downstream action such as settlement by state.

**Worked example:** Claim, source, match rule, validity revision, labels, UI mapping, policy revision, owner and initial cache are all filled. The failing case (empty evidence shown as "Delivery confirmed") gets a six-row remediation covering missing, supported, dispatch-only, wrong subject, contradicted and conflicting evidence. A stale-cache branch runs from amber to birch. No causal over-claim is made ("makes no claim that the parcel was in fact delivered"). The "Allowed action | show status; do not trigger automated settlement" line reads as global and is never exercised for any state.

**Three weakest passages:**

- `SKILL.md`: "Keep confidence labels weaker than their evidence basis" literally requires under-claiming every time. The intended rule is "never stronger than".
- `SKILL.md`: "supported only for a matching authoritative record; otherwise unverified, with conflicts exposed separately". This default omits the `contradicted` state that the design sketch and the example both use, so a contrary record would fall into "unverified".
- `references/worked-example.md`: "Allowed action | show status; do not trigger automated settlement". The allowed action for each evidence state, required by the Specify step and the Propagation pattern, is filled once and never shown to differ by state.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Attach support to the exact claim it establishes; evidence of dispatch must not become certainty about delivery merely because the identifiers match. | trustability | Partly | Trustability also scopes claims to what evidence supports. Matching by claim type is certainty's own mechanism. |
| 2. Propagate unknown as a meaningful result rather than replacing it with the most likely answer and a confirmed label. | trustability | Transferable | Trustability's "keep unknowns different from favorable evidence" is the same acceptance question with a different noun. |
| 3. Expose evidence conflicts as conflicts; counting agreeing sources without resolving their authority does not establish a warranted certainty level. | trustability | Partly | Not hiding counterexamples transfers. Source-authority resolution for a label level is certainty-specific. |
| 4. Keep confidence labels weaker than their evidence basis; repetition of the same assertion through caches must not make it more established. | consistency | Specific | Consistency asks whether cached and authority values agree. Whether repetition raises support is a certainty question. The first clause's wording is defective (see fix list). |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 5 (1): Rule 2 is interchangeable with a trustability rule.
- Item 9 (1): the Specify step repeats "ask at most three questions", and Rule 4 is misleadingly worded.

### 020 completeness

**Description and boundary:** Required-item presence, identity triggers and the comprehensiveness/correctness pointers match the map ("every required member ... in an explicitly bounded set"). The Ask clause in the description is conditional and matches the guard question.

**Repository actions and design depth:** The skill gives an identity set-difference with separate duplicate and unexpected reporting, a cursor rule for page boundaries, expected membership derived independently from a condition table, and a snapshot or reconciliation choice. The `frequency/missing/unexpected/duplicates` sketch can be applied directly. The changing-source and conditional-membership interventions are stated in the guide but have no worked example.

**Worked example:** Revision, ordered rows, predicate, required identities, representation criterion, cursor, page capacity (labeled illustrative), continuation contract, duplicate and unexpected policies, initial output and owner are all filled. The failing case shows equal counts (3 = 3) while oak is missing and maple duplicated. The before/after carried cursor trace and two negative controls (an extra member, an interrupted traversal) are correct. Both faults are explicitly supplied by the fixture, and the example makes no causal over-claim.

**Three weakest passages:**

- `SKILL.md`: "Keep conditional members in the universe when their stated condition holds". This is a rule and a design-guide row with no example. The fixture predicate is "every row in inventory amber", so there is no conditional member.
- `references/design-guide.md`: "Use an available snapshot or an agreed reconciliation pass". The changing-universe branch named in Workflow step 3 has no filled trace. The limits admit that "changing-source coverage" is not shown.
- `SKILL.md`: "every member of the declared fixture set represented". The production default refers to a "fixture set" instead of the declared required set, which blurs the test fixture with the real universe.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Compare required identities, not only totals; duplicate rows can replace a missing member without changing the observed count. | comprehensiveness | Specific | Subject breadth has no member identity or duplicate-count mechanism. |
| 2. Keep conditional members in the universe when their stated condition holds; filtering them out before comparison erases the omission being checked. | comprehensiveness | Partly | Deriving the expected set independently transfers (comprehensiveness: "rather than the existing table of contents"). Conditional membership predicates are completeness-specific. |
| 3. Accept a member as covered only at its required representation boundary; a source row does not prove that the corresponding export row exists. | comprehensiveness | Partly | "Don't credit a topic heading as coverage" has the same structure. The export boundary is the completeness framing. |
| 4. Keep missing identities separate from unexpected identities; extra output cannot compensate for a required member that never appeared. | comprehensiveness | Transferable | "Extra subjects cannot compensate for a missing required subject" is the same acceptance question with a different noun. Verification already requires separate computation. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 5 (1): Rule 4 is transferable and duplicates Verification.
- Item 9 (1): the Specify step repeats "ask at most three questions".

### 028 conformance

**Description and boundary:** "Already chosen rules", three triggers, the conditional Ask clause and the standardizability pointer match the map. Correctness is routed in the body. The guard question covers both siblings.

**Repository actions and design depth:** The skill supports schema gates, lexical predicates with rule ids, binding a result to the loaded revision, per-rule result enumeration with unknown/manual states, and exception records. These are concrete checker changes. The `check_event` sketch returns only a findings list, so it cannot emit the `unknown`, `not-applicable` or `exempted` states that the Check-coverage pattern and the example require.

**Worked example:** Rule set and revision, artifact revision, applicability, both predicates as text, valid and invalid names, result states, initial check inventory and owner are filled. The failing case (a partial checker reports the whole rule set passed) gets a five-artifact after table, a default-insertion negative and an exception control with an out-of-scope artifact. Two gaps remain. Applicability is "both rules apply to every event", so `not-applicable` is never exercised. A missing kind yields spelling `unknown` while a non-text kind yields spelling `fail`, and the sketch states the second asymmetrically ("returns false for nontext") without justification in the rule text.

**Three weakest passages:**

- `references/design-guide.md`: "findings.append({rule: "required-kind", path: "kind"})". This findings-only sketch cannot represent the five result states the skill specifies. An agent copying it rebuilds the "empty finding list means pass" problem the Limits section warns about.
- `references/worked-example.md`: "Applicability | both rules apply to every event in this fixture". The applicability predicate, and so the `not-applicable` state that the Done checklist asks to resolve, is never exercised.
- `references/worked-example.md`: "The numeric value is an illustrative invalid fixture input; confirm with the user/stakeholder before adopting these acceptance fixtures." The value `7` is not a target. This confirmation label is filler.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Check the original artifact before applying schema defaults; inserting a required field produces a changed artifact, not proof that the original conformed. | standardizability-standardization-standard | Specific | Selecting a convention has no mutating-validator hazard. This is about artifact checking. |
| 2. Keep not-applicable and unchecked distinct from passed; an empty check set cannot establish that an artifact satisfies the selected rules. | correctness | Transferable | Untested contract cases are likewise not passes. This is the shared "unfinished work is not success" safeguard that the contract places in Verification. |
| 3. Attribute a finding to the rule's actual predicate and artifact location; a generic "invalid" message cannot establish which obligation was violated. | correctness | Partly | A failing behavioral case should also identify its contract clause. Rule-id attribution of artifact findings is conformance framing. |
| 4. Keep an accepted exception visible beside the unmet rule; a waiver is not evidence that the artifact satisfied that rule. | standardizability-standardization-standard | Partly | Standardizability keeps "exceptions attached to the adopted convention". Here the result state of a check is the question. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 5 (1): Rule 2 is the shared unfinished-work safeguard.
- Item 9 (1): the Specify step repeats itself, and the example has a filler confirmation line.

### 029 consistency

**Description and boundary:** Agreement between representations, three triggers and the accuracy/integrity pointers match the map. Two defects:

- The map says "Ask the user which agreement model applies", but the description has no such clause, and uniformity (which points here) is not named anywhere in this skill.
- The guard question "Are representations disagreeing at the same revision" is narrower than the skill. The description trigger "the cache shows an older status" and Workflow step 4 both handle cross-revision staleness under a freshness rule.

**Repository actions and design depth:** The skill supports revision-aware cache validation, common-snapshot reads, explicit equivalence maps and atomic state+revision entries. The `read_view` sketch can be applied directly, and it states honestly that `read_at` may not exist. Concurrency and partitioned behavior are explicitly out of scope. The interrupted-refresh intervention (design row 4) is not traced.

**Worked example:** Entity, authority history, initial active revision, both initial views, the update, the read boundary, both vocabularies, the equivalence map, authority support, the unavailable policy and the owner are filled. It shows the failing stale list and the hypothetical relabel, an after trace with a vocabulary mapping ("sent" agreeing with "shipped"), an authority-unavailable failing branch and a wrong-source control. The relabel failure is described in one sentence, not run as a trace.

**Three weakest passages:**

- `evals/029-consistency.json` and the `SKILL.md` guard: "Are representations disagreeing at the same revision". Taken literally, a user who answers "no, the cache is older" is told it is not this skill, although the stale-read pattern is this skill's own.
- `SKILL.md`: "Route choosing common vocabulary to `standardizability-standardization-standard`". This omits `uniformity` (peer conventions), the sibling that points back here and that owns "make these APIs consistent".
- `references/design-guide.md`: "Store state and its revision as one read-model entry under the actual storage mechanism". This is the only remedy for the stamped-revision failure (Rule 4, Failure mode 2), and it has no traced interrupted-refresh case.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Compare agreement only at the declared state boundary; different revisions must not be called contradictory snapshots without applying the chosen freshness rule. | integrity | Specific | Integrity binds mutations to the current version. Classifying a read comparison by revision boundary is consistency's question. |
| 2. Define semantic equivalence for each compared field; different labels may agree, while identical labels can conceal different state meanings. | uniformity | Transferable | Uniformity's "must not acquire the same meaning merely by sharing a name" is the same check. |
| 3. Do not use mutual agreement as evidence of factual accuracy; two views can share the same wrong source and still satisfy their agreement contract. | integrity | Transferable | Integrity has the same boundary rule ("Don't call unchanged or provenance-checked data accurate"). Here it is also duplicated by Use when and a done item. |
| 4. Keep the revision attached to the returned state; updating its label without updating its values fabricates agreement at a revision the view never held. | certainty | Partly | Certainty also stores the evidence revision with a cached label. Fabricated agreement between values is consistency-specific. |

Transfer counts: 2 transferable; 1 partly; 1 specific.

**Rubric:** 1:1, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **17/20**.
- Item 1 (1): the uniformity boundary is missing, and the map's "Ask the user which agreement model" is absent from the description.
- Item 5 (1): two of four rules are transferable.
- Item 9 (1): the Specify step repeats itself, and Rule 3 duplicates Use when.

### 031 correctness

**Description and boundary:** Behavior against its specification, three triggers, a conditional Ask clause and three Not-for pointers (accuracy, completeness, conformance) match the map. At 341 characters it has almost no room left.

**Repository actions and design depth:** The skill supports aligning predicates with an inclusive rule, adding a state precondition, placing a mutation on the accepted path, and replacing a circular oracle with a rule-derived table. The `apply_discount` sketch can be applied directly. The trigger "reject expired requests" (a time/clock condition) has no example or design note, such as an injected clock or equality at expiry.

**Worked example:** Rule source and revision, operation, threshold and discount (labeled illustrative), eligibility, three outputs, initial persisted state, effect boundary and owner are all filled. The expected table is derived from the rule. The failing case at equality is shown (10000 returns ineligible and the stored state stays unused). The after trace, a repeated-use negative and an output-correct/state-wrong mutant are all present. The arithmetic is correct. Claims stay within the fixture.

**Three weakest passages:**

- `SKILL.md`: "For inclusive or exclusive bounds, test equality itself; nearby values cannot settle the boundary predicate." This is the fourth statement of the same equality instruction (Design step 3, Rule 4, a done item, a failure mode). It is repetition, not added depth.
- `SKILL.md` description: "reject expired requests". It is a promised trigger with no time-boundary example or clock-control guidance anywhere in the skill.
- `references/worked-example.md`: "The old implementation applies the discount only when total is greater than 10000". The defective predicate is described but not shown as code, so the "before" source the agent would edit is implicit.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Derive expected results from the chosen behavior contract, not a copy of the function's current branches; otherwise a wrong predicate supplies its own oracle. | conformance | Partly | Deriving checks from the rule text rather than the checker transfers. A behavioral oracle is correctness framing. |
| 2. Compare state effects as well as return values when the contract names both; a correct response with the wrong transition still violates the specified behavior. | accuracy | Specific | Accuracy compares a value with a reference and has no state-transition obligation. |
| 3. Keep precondition failures distinct from valid-input results; returning a plausible normal value for a prohibited state can conceal the missing contract guard. | accuracy | Specific | Refusing a prohibited state is a contract question with no reference-error equivalent. |
| 4. Test both sides of every specified boundary, including equality; passing nearby cases cannot show that the boundary predicate itself is right. | accuracy | Transferable | Accuracy Verification already requires "cases just inside and outside the tolerance"; conformance requires "accepted and rejected boundary forms". |

Transfer counts: 1 transferable; 1 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 5 (1): Rule 4 is transferable.
- Item 9 (1): the equality instruction appears four times, and the Specify step repeats itself.

## Cross-skill counts, evidence and limitations

All 24 rules were reviewed: 6 transferable, 11 partly and 7 specific. These are editorial judgments, not empirical model evaluations. Every workflow step in every skill contains an If/then decision. Every Clarify step opens with the eval's routing question and directs reading the code and documents first. No standard is cited, so no allowlist permission is exercised. No numeric value appears unlabeled. Fixtures are synthetic, and no runtime, production or stakeholder exercise was performed. Routing ties and transfer labels are reviewer judgments.

## Fix list

1. **003 accuracy**, `references/design-guide.md`, "Do not silently fit a more complex correction until it matches the same evaluation cases." *Defect:* it instructs fitting to held-out cases, the opposite of the skill's separation rule. **Severity: must-fix.** *Fix:* replace it with "Do not fit a more complex correction without supporting paired data and domain confirmation; fit it on fitting cases only and accept it only if it meets the criterion on evaluation cases not used to fit or select it."
2. **003 accuracy**, `SKILL.md` Use when ("Require the quantity, units, reference authority, and acceptable error model.") and `evals/003-accuracy.json` should_trigger[3] (extracted dates against reviewed documents). *Defect:* the eval routes non-numeric value error here, but the skill only models numeric error. **Severity: should-fix.** *Fix:* add to Use when: "For categorical or text values, require a per-field match rule (exact, or normalized under a stated normalization) and report mismatched, unevaluated and normalized-only cases per field." Add a design-guide row: "Extracted field differs from reviewed source -> compare under the confirmed normalization (for example date format) before mismatch -> verify with a pair that differs only in format and a pair that differs in value." Add a three-line negative to the worked example: a date written in a different format matches after normalization, and a different day fails. If this is not wanted, narrow the eval positive to numeric quantities instead.
3. **003 accuracy**, `SKILL.md` Specify, "compare unrounded paired values against the stakeholder's reference, with pass/fail left open until tolerance is confirmed". *Defect:* the default proposes no target. **Severity: should-fix.** *Fix:* append "and propose an illustrative absolute tolerance in the quantity's unit (the worked example uses 0.5 g) as an example only; confirm with the user/stakeholder; report per-case errors without pass/fail until confirmed."
4. **003 accuracy**, `references/worked-example.md` uncertainty branch, "Supply reference interval [99.9, 100.1] g and corrected reading=100.6 g." *Defect:* the verdict rests on one endpoint that exactly equals the tolerance. **Severity: note.** *Fix:* use interval [99.8, 100.2] g. Possible absolute errors are then 0.4 to 0.8 g, which clearly spans 0.5 g, and the case is indeterminate whether or not the bound is inclusive.
5. **016 certainty**, `SKILL.md` Rule 4, "Keep confidence labels weaker than their evidence basis". *Defect:* the wording is inverted and misleading. **Severity: must-fix.** *Fix:* "Never present a label stronger than its evidence basis; repeating the same assertion through caches or copies must not raise its support level."
6. **016 certainty**, `SKILL.md` Specify default, "supported only for a matching authoritative record; otherwise unverified, with conflicts exposed separately". *Defect:* it omits the `contradicted` state that the design guide and the example use. **Severity: should-fix.** *Fix:* "supported for a matching authoritative assertion of the claim, contradicted for a matching authoritative contrary assertion, conflicting when both exist, otherwise unverified".
7. **016 certainty**, `references/worked-example.md`, "Allowed action | show status; do not trigger automated settlement". *Defect:* the allowed action per state is never exercised. **Severity: should-fix.** *Fix:* make it per state ("supported: settlement may be triggered; all other states: show status only, no settlement") and add a "Settlement calls" column to the after table: 1 for the supported row and 0 for every other row, including the stale-cache branch.
8. **016 certainty**, `SKILL.md` Rule 2, "Propagate unknown as a meaningful result ...". *Defect:* it transfers to trustability. **Severity: should-fix.** *Fix:* delete it (Design step 3 and Verify step 4 already enforce it). Replace it with "Re-qualify a cached label whenever its recorded evidence or policy revision differs from the current one; a label is valid only for the revision stored with it."
9. **020 completeness**, `SKILL.md` Rule 2 and `references/design-guide.md` row 3 (conditional cases). *Defect:* conditional membership is not exemplified. **Severity: should-fix.** *Fix:* add a "Conditional member" section to the worked example. Membership predicate: "rows in inventory amber, plus archived rows when include_archived=true". Add a source row `elm` (archived) with include_archived=true. The faulty expected list is built after the export filter and omits elm, so missing={}. The corrected expected list, derived from the condition table, gives missing={elm}.
10. **020 completeness**, `SKILL.md` Rule 4, "Keep missing identities separate from unexpected identities ...". *Defect:* it transfers to comprehensiveness and duplicates Verification. **Severity: should-fix.** *Fix:* delete it. Replace it with "Advance a traversal cursor from the last identity actually emitted, not from the next unread one; a skipped boundary member leaves no error and an empty final page."
11. **020 completeness**, `SKILL.md` Specify, "every member of the declared fixture set represented". *Defect:* it conflates the fixture with the universe. **Severity: note.** *Fix:* change "declared fixture set" to "declared required set at its revision".
12. **028 conformance**, `references/design-guide.md` sketch `check_event`. *Defect:* it cannot emit unknown/not-applicable/exempted, and the asymmetry between missing and non-text kind is unexplained. **Severity: should-fix.** *Fix:* replace it with a per-rule result map: `results = {}`; `results["required-kind"] = pass if contains kind and is_text(kind) else fail`; `results["kind-spelling"] = unknown if not contains kind else (pass if is_text(kind) and lower_snake_name(kind) else fail)`; apply `not-applicable` from each rule's applicability predicate and `exempted` from a matching exception record before returning. State in the example that a non-text kind fails spelling because the supplied rule requires lowercase ASCII text.
13. **028 conformance**, `references/worked-example.md`, "Applicability | both rules apply to every event in this fixture". *Defect:* the not-applicable branch is never exercised. **Severity: should-fix.** *Fix:* add a third fixture rule: "task-key-required: applies only when kind starts with task_; task_key must be text". Add after-table rows: {kind:"build_started"} gives task-key-required not-applicable, and {kind:"task_started"} without task_key gives fail.
14. **028 conformance**, `SKILL.md` Rule 2, "Keep not-applicable and unchecked distinct from passed ...". *Defect:* it is the shared unfinished-work safeguard (transferable). **Severity: should-fix.** *Fix:* move it into Verification, which already records unchecked predicates. Replace it with "Bind each result to the rule revision the checker actually loaded; a pass against an older revision says nothing about rules added or changed since."
15. **028 conformance**, `references/worked-example.md`, "The numeric value is an illustrative invalid fixture input; confirm with the user/stakeholder before adopting these acceptance fixtures." *Defect:* filler. **Severity: note.** *Fix:* delete the two lines. The header already labels the fixture defaults.
16. **029 consistency**, `SKILL.md` Use when and description. *Defect:* there is no boundary with `uniformity`, which points here. **Severity: should-fix.** *Fix:* add the bullet "Route aligning naming or field conventions across peer interfaces to `uniformity`; matching conventions does not establish that values agree." Extend the description's Not-for: "Not for external reference error (see accuracy), unauthorized edits (see integrity), or peer naming conventions (see uniformity)." This gives about 300 characters. Rebuild the index afterwards.
17. **029 consistency**, `evals/029-consistency.json` routing_question and the matching `SKILL.md` Clarify guard, "Are representations disagreeing at the same revision, ...". *Defect:* the question excludes the skill's own stale-read case. **Severity: should-fix.** *Fix:* change both (plus the two should_trigger clarifying_question copies and the consistency near_miss copy in `evals/107-uniformity.json`) to "Do representations of the same state disagree under an agreed revision or freshness rule, is a value wrong against reality, or was data altered incorrectly?" `tests/test_routing_guard.py` requires the guard and the eval to match exactly.
18. **029 consistency**, `SKILL.md` Rules 2 and 3. *Defect:* both are transferable, and Rule 3 duplicates Use when and a done item. **Severity: should-fix.** *Fix:* delete Rule 3. Rewrite Rule 2 as "Apply a label-equivalence map only after the revision boundary is satisfied; an alias match between different revisions is staleness, not agreement." Add "Write a read-model value and its revision in one update; a refresh that can fail between them can stamp new revisions onto old values." Then add an interrupted-refresh trace to the worked example: the cache keeps cedar/amber/packed after the failed write, never cedar/birch/packed.
19. **031 correctness**, `SKILL.md` Verification, "For inclusive or exclusive bounds, test equality itself; nearby values cannot settle the boundary predicate." and Rule 4. *Defect:* repetition, and Rule 4 is transferable. **Severity: should-fix.** *Fix:* delete the Verification sentence, which is covered by "equality boundaries" in the previous sentence. Replace Rule 4 with "Resolve conflicting specification sources before writing expectations; a test table encoding one of two disagreeing sources proves agreement only with that choice." This comes from the design guide's oracle boundary.
20. **031 correctness**, description trigger "reject expired requests". *Defect:* a promised branch with no example. **Severity: note.** *Fix:* add a design-guide row: "Expiry check reads the wall clock directly -> inject the clock and compare at the contract's inclusive or exclusive expiry instant -> verify at expiry minus one unit, at expiry and at expiry plus one unit."
21. **All six skills**, `SKILL.md` Specify: a skill-specific "Ask at most three questions about ..." sentence followed by "State every assumption ... ask at most three questions, and stop ...". *Defect:* duplicated instruction. **Severity: should-fix.** *Fix:* merge them into one sentence per skill, for example (accuracy): "State every assumption and proposed default to the user before building; ask at most three questions, about reference authority, error/tolerance, and operating conditions, and stop for the user's reply only when a decision goes beyond the smallest version." `scripts/add_workflow_guards.py` accepts this sentence as equivalent: it still matches the assumptions, "at most three questions" and stop-only-when-beyond-the-smallest-version patterns, so the script will not re-add the shared sentence.

Severity totals for batch 15: 2 must-fix, 15 should-fix, 4 notes.

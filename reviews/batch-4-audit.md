# Batch 4 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 4 in nfr-list.json (023, 025, 060, 078, 090, 106), including the approved pilot 078-readability, every file under their `references/` directories, and the matching `evals/NNN-slug.json`. The authoring contract (CONTRIBUTING.md), rubric, disambiguation map and allowlist provide the contract; reviews/batch-9-audit.md was used only as a format model. No other review file was read as evidence. This is an agent review, not an independent human or blinded evaluation. The working tree had uncommitted changes from other work at audit time; findings describe the files as read. No skill, eval, catalogue, index or validator was changed.

- **The Clarify handoff target is missing in four of six skills.** Every Clarify step says "if the answer names a sibling in Use when / Don't use when, hand off to that skill." For 023 (readability, understandability), 025 (readability, comprehensiveness) and 106 (comprehensibility, comprehensiveness), neither routing-question sibling appears in that section. For 060, `attractiveness` is missing. This cluster is the most confusable in the catalogue (understand / comprehend / read / concise), so the gap matters more here than anywhere else.
- **Two skills fall below the 17/20 approval bar.** 023 comprehensibility and 106 understandability score 16/20. Causes: the guard handoff defect, a description Ask clause that disagrees with the routing question (023) or tells the host to ask "Before routing" (106), and rules that transfer to readability or self-descriptiveness.
- **Rules overlap inside the cluster.** 34 rules: 6 transferable, 9 partly, 19 specific. Transferable pairs are visible duplicates. Readability rule 7 and comprehensibility rule 2 both forbid a "simpler synonym" swap. Readability rule 1 and conciseness rule 5 both reject abbreviations. Self-descriptiveness rule 5 and understandability rule 1 both separate initiated or accepted work from confirmed results. The skills do not say which one owns each rule.
- **Worked examples rarely show a remediation outcome with outputs.** Conciseness (source -> candidate -> rejected tempting cut, word counts recomputed as 36 and 18) and readability (before/after code) have real before/after pairs. Legibility lists failing transcriptions but no candidate rendering change. Self-descriptiveness shows only the corrected view. Comprehensibility shows the original and rewritten text but no question that the original fails. Readability has no failing case at all.
- **The readability pilot breaks two counting rules.** It has 7 Rules of thumb (contract: 4-6), and its combined footprint is 314 lines (guideline 200-300; not a ceiling). The contract preserves approved pilot content unless the user requests changes, so these are reported, not silently fixed.
- **Every design guide uses bullets, not decision tables, and none has a sketch.** No code, config or pseudocode block appears in any 023/025/060/090/106 guide. For legibility (rendering style), self-descriptiveness (state-to-view mapping) and understandability (state ownership), a short sketch applies.
- **Repeated sentence.** As in batch 3, every Specify step states the three-question limit twice.

## Structure and description measurements

Measured with a script over the current working tree. Line counts include blank lines; body excludes frontmatter. Combined = full SKILL.md + all references. These are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 023 comprehensibility | 343 | 127 / 132 | design-patterns.md: 35; worked-example.md: 34 | 201 | 5 / 7 / 4 |
| 025 conciseness | 295 | 129 / 134 | design-patterns.md: 35; worked-example.md: 38 | 207 | 6 / 6 / 5 |
| 060 legibility | 346 | 128 / 133 | design-patterns.md: 35; worked-example.md: 31 | 199 | 5 / 6 / 5 |
| 078 readability | 321 | 161 / 166 | calculation-example.md: 72; reading-review-protocol.md: 76 | 314 | 7 / 8 / 5 |
| 090 self-descriptiveness | 346 | 132 / 137 | design-patterns.md: 35; worked-example.md: 31 | 203 | 6 / 7 / 4 |
| 106 understandability | 350 | 130 / 135 | design-patterns.md: 36; worked-example.md: 40 | 211 | 5 / 7 / 5 |

Validator: `python scripts/validate_skills.py --only 27,32,63,79,96,100,23,25,60,78,90,106` reported 0 errors; `tests.test_routing_guard` passed. Each guard quotes its eval's routing_question exactly (script-checked). 106's description is at the 350-character limit.

Handoff-target check (eval `near_miss[].intended_sibling` compared with backticked slugs in Use when / Don't use when):

| Id | Eval siblings | Present in Use when section | Missing |
| --- | --- | --- | --- |
| 023 | readability, understandability | neither | readability, understandability |
| 025 | comprehensiveness, readability | neither | comprehensiveness, readability |
| 060 | attractiveness, readability | readability | attractiveness |
| 078 | comprehensibility, legibility | both | none |
| 090 | communicativeness, comprehensibility | both | none |
| 106 | comprehensibility, comprehensiveness | neither | comprehensibility, comprehensiveness |

Description Ask clauses compared with the routing question:

| Id | Description Ask | Routing-question options | Consistent? |
| --- | --- | --- | --- |
| 023 | "misunderstood meaning, reading flow, or missing topics?" | meaning / reading structure / whole-system model | No: offers missing topics (comprehensiveness) instead of whole-system (understandability) |
| 025 | none | - | n/a |
| 060 | "if characters vs reading flow is unclear" | recognition / meaning-flow / aesthetic appeal | Partial: drops aesthetic |
| 078 | "reading flow, missing concepts, or character recognition?" | representation / glyph recognition / missing concept | Yes |
| 090 | "current state/actions or standalone explanation?" | state-action / feedback timing / standalone explanation | Partial: drops timing |
| 106 | "Before routing comprehension requests, Ask the user: whole-system relationships or one explanation?" | whole-system / one explanation / missing topics | Partial, and tells the host to ask "Before routing", which the contract says hosts cannot do |

## Per-skill findings

Transferable = the whole bullet could serve the named sibling unchanged. Partly = the technique transfers but the acceptance framing must change. Specific = the sibling has a different acceptance question. Verdicts use repository conventions, not standard definitions.

### 023 comprehensibility

**Description and boundary:** Interpreting one explanation versus reading flow, whole-system model and in-context cues matches the map. The description's Ask clause offers "missing topics" while the routing question offers "a whole-system mental model", so a host and the body ask different questions. The Use when section lists conciseness, comprehensiveness and legibility, but not the two siblings the guard names.

**Repository actions and design depth:** Proposition map, contrast case and unaided interpretation protocol are concrete documentation actions and correctly forbid changing access code to make a sentence true. No code is involved, and none needs to be.

**Worked example:** Permission contract, original text, candidate text and an answer key are filled. "So a reader might infer reviewers must wait for approval" is properly hedged. But there is no failing case with outputs: the key never shows which question the original text fails (for example, "Can the assigned reviewer see a submitted report?" cannot be answered from "Approval expands visibility.").

**Three weakest passages:**

- `SKILL.md` description: "Ask the user: misunderstood meaning, reading flow, or missing topics?" - Disagrees with the routing question's third option (whole-system model), so the two asks route vague prompts differently.
- `SKILL.md` Use when / Don't use when: routes to `conciseness`, `comprehensiveness`, `legibility` only - The guard's alternatives (readability, understandability) are absent, so the handoff cannot fire.
- `references/worked-example.md`: "| Input role/state question | Source-key answer |" - Only the key for the rewrite is given; without an "answerable from original?" column, the before/after remediation is asserted rather than shown.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do bind ambiguous pronouns to the actual actor and object; an explanation that reads smoothly but assigns permission to the wrong role remains misunderstood. | readability | Transferable | Readability's prose pattern already requires identifying "actor_required_action_condition_and_exception"; the bullet works there unchanged. |
| 2. Do define an unfamiliar domain distinction where this audience needs it; replacing the term with a familiar but different concept creates false understanding. | readability | Transferable | Readability rule 7 states the same synonym-substitution prohibition. |
| 3. Do contrast an excluded case when examples could imply an unrestricted rule; positive examples alone can teach permissions the explanation was meant to limit. | readability | Specific | Reading effort does not accept inferred scope of a rule. |
| 4. Do distinguish a causal condition from mere event order; after an event does not mean because of that event unless the source establishes that implication. | understandability | Partly | Causal paths are understandability's model; within one explanation the framing is local. |
| 5. Don't repair a missing concept by formatting or renaming alone; check which inference the reader can now make that the original explanation failed to support. | readability | Specific | This is the boundary itself: it rejects readability-type fixes as acceptance for this skill. |

Transfer counts: 2 transferable; 1 partly; 2 specific.

**Rubric:** 1:1, 2:2, 3:1, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **16/20 (below 17)**. Item 1: description Ask disagrees with the routing question. Item 3: guard handoff targets missing. Item 5: two rules duplicate readability. Item 9: repeated three-question limit.

### 025 conciseness

**Description and boundary:** Shortening while preserving meaning, versus missing topics and reading structure, matches the map. The legibility pointer in the description is weak (character recognition is rarely confused with verbosity), while the body's more relevant siblings (comprehensibility, simplicity) are not in the description. The Use when section lacks both guard siblings (readability, comprehensiveness).

**Repository actions and design depth:** Proposition inventory, same-rule counting, displaced-cost accounting and behavioral checks for condensed code are executable. No design sketch is needed for prose, but the code-condensation branch ("Verify code behavior if the condensed artifact is executable") has no example.

**Worked example:** Real before/after with recomputed counts (36 -> 18 whitespace-separated words, independently verified), a proposition map, and a rejected tempting cut. One problem: "The illustrative counts are 36 before and 18 after ... confirm with the user/stakeholder" labels literal, checkable facts as illustrative and as needing confirmation. Only the 10% target is a proposal. It also never states that the 50% reduction meets the illustrative 10% target, which is the actual decision.

**Three weakest passages:**

- `references/worked-example.md`: "The illustrative counts are 36 before and 18 after, removing 18 words; confirm with the user/stakeholder." - Measured counts are not targets; labeling them illustrative makes the evidence look unconfirmed.
- `SKILL.md` Use when / Don't use when: routes to `comprehensibility` and `simplicity` only - The guard's alternatives (readability, comprehensiveness) are absent.
- `SKILL.md` description: "recognizing characters (see legibility)" - Uses one of three Not-for slots on an unlikely confusion and omits the nearer comprehensibility boundary.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do merge only claims with the same actor, condition, and obligation strength; similar wording can encode different duties that a shorter sentence would erase. | readability | Specific | Merging for less representation is a conciseness operation; readability reorders and renames. |
| 2. Do remove framing that adds no proposition before cutting domain qualifiers; deleting the exception is a meaning change, not a concise expression of the rule. | comprehensiveness | Specific | Breadth of coverage does not decide what to cut first. |
| 3. Do count displaced definitions and cross-references when shortening a passage; moving all necessary context elsewhere can hide rather than remove representation cost. | readability | Specific | Total representation cost is conciseness's measure. |
| 4. Do preserve repeated material when separate use contexts genuinely need it; forcing a single distant statement can make an apparently shorter artifact incomplete. | readability | Partly | Readability also keeps conditions near consequences; the repetition-retention decision is local. |
| 5. Don't use opaque abbreviations to meet a length target; decoding instructions and a new glossary entry can exceed the redundancy supposedly removed. | readability | Transferable | Readability rule 1 rejects the same abbreviation trade-off. |
| 6. Don't equate fewer code tokens with preserved semantics; a condensed expression that changes evaluation, exceptions, or observable effects is a different implementation. | readability | Transferable | Readability's Design step and failure modes impose the same semantic-preservation rule on code rewrites. |

Transfer counts: 2 transferable; 1 partly; 3 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **17/20**. Item 3: guard handoff targets missing. Item 5: two transferable rules. Item 9: repeated three-question limit.

### 060 legibility

**Description and boundary:** Visual character recognition versus reading flow, appeal and the accessibility branch matches the map. It correctly refuses accessibility-conformance claims. WCAG is permitted for id 60 but is not cited, which is a defensible choice. The Use when section lacks `attractiveness`, which the guard names.

**Repository actions and design depth:** Actual/fallback glyph inspection, clipping checks and unaided transcription are concrete. The skill never shows what a code/style change looks like (for example a style rule selecting distinct zero or l forms, or a monospace identifier style), so an agent knows how to test but not what to try.

**Worked example:** Literal identifier, confusion pairs and clipping and substitution failures are filled. There is no candidate rendering change with a before/after result: every row is a possible viewer response, and the recorded conditions are listed as fields but never filled ("Record the actual display/medium, font used, scaling ...").

**Three weakest passages:**

- `references/worked-example.md`: "Record the actual display/medium, font used, scaling, background, and audience context for every candidate." - The example names these inputs but fills none of them, against the contract's "Fill every input named in a worked example".
- `references/worked-example.md`: "| Viewer transcribes `asset_00Il` | Uppercase O was confused with zero |" - Failing case without a remediation; no "after" render shows the confusion resolved.
- `SKILL.md` Use when / Don't use when: no `attractiveness` bullet - The guard's "aesthetic appeal" answer has no handoff target.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do test the actual confusing glyph pairs in their rendered context; a font that looks clear in a specimen may still obscure the identifier this audience must recognize. | readability | Specific | Readability does not test glyph discrimination. |
| 2. Do preserve the literal identifier while improving its rendering; replacing a confusing source character changes the content rather than proving it distinguishable. | readability | Specific | Readability may rename locals; legibility must not change content. |
| 3. Do inspect fallback rendering as well as the requested font; missing glyph support can make the delivered symbols differ from the design specimen being accepted. | attractiveness | Partly | Delivered-versus-specimen rendering also affects appeal; symbol recognition is the local acceptance. |
| 4. Do retain difficult characters in the recognition set; removing them can improve an error count without repairing the visual confusion the user reported. | readability | Partly | Not cherry-picking easy cases is a shared measurement safeguard; the glyph set is local. |
| 5. Don't accept larger text that hides required suffixes through clipping; visible glyph recognition cannot compensate for content no longer presented to the viewer. | accessibility-access-control | Partly | Content loss under resizing is also an accessibility concern; recognition framing is local. |

Transfer counts: 0 transferable; 3 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**. Item 3: guard handoff target `attractiveness` missing. Item 9: repeated three-question limit.

### 078 readability (approved pilot)

**Description and boundary:** Naming, ordering and nesting versus glyph recognition and missing concepts is clear. The Ask clause matches the routing question. The Use when section lists both guard siblings plus understandability and correctness. Conciseness appears only in Definition.

**Repository actions and design depth:** Direct code actions (rename locals, expose intermediate, guard clauses, keep serialized keys) with a preservation table per artifact type. This is the most executable skill in the batch for a coding agent. It has no separate design guide; its protocol serves that role.

**Worked example:** A real before/after Python rewrite, an answer key and preservation inputs (empty list, discount, fee, missing key, keyword callers). The rewrite is semantically equivalent as shown. There is no failing case: no reader answers wrong, no candidate rewrite is rejected (for example one that reorders the fee and discount), and "If the new name still fails" stays conditional.

**Three weakest passages:**

- `SKILL.md` Rules of thumb: seven bullets - The contract caps the list at 4-6. Rule 7 duplicates comprehensibility rule 2, and rule 1 duplicates conciseness rule 5.
- `references/calculation-example.md`: "If the new name still fails to convey the intended subtotal, revisit the domain term with the reader." - The only failure path is hypothetical; the contract requires a failing case with fixture inputs and outputs.
- `SKILL.md`: "Acceptance: required answers correct within an illustrative 2-minute reading budget." - Properly labeled, but the same 2-minute proposal appears in SKILL.md, the protocol and the example (three places), so it reads as a de facto default.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do name a local value for its domain meaning or unit; don't shorten it merely to match an abbreviation that the intended reader does not already use. | conciseness | Transferable | Conciseness rule 5 makes the same abbreviation judgment. |
| 2. Do expose a meaningful intermediate result when it removes mental unpacking; don't introduce a chain of aliases that makes readers chase the same value. | conciseness | Specific | Adding a line to cut unpacking is the opposite of a length goal. |
| 3. Do use guard clauses when they let intended readers trace branch outcomes with less backtracking; preserve effect and exit order, and keep the nesting when flattening merely moves the reading burden to scattered early returns. | legibility | Specific | Control-flow reading order has no counterpart in glyph recognition or concept explanation. |
| 4. Do keep a condition and its consequence visibly connected; don't scatter a short explanation across helpers or references just to reduce local line count. | conciseness | Partly | Conciseness rule 3 counts displaced context; reading proximity is the local framing. |
| 5. Do clarify an opaque external key with a meaningful local name at its use site, so readers can follow the value without changing the wire contract; don't rename a serialized key or public parameter merely to improve its spelling. | comprehensibility | Specific | A code-level naming technique with a contract-preservation constraint. |
| 6. Do retain an obligation's actor, condition, exception, and strength when splitting a sentence; don't turn a conditional requirement into an unconditional instruction. | conciseness | Partly | Conciseness rule 1 protects the same fields when merging; splitting is the local operation. |
| 7. Don't replace a domain-specific expression with a supposedly simpler synonym until the intended readers confirm that it carries the same meaning. | comprehensibility | Transferable | Comprehensibility rule 2 states the same synonym prohibition. |

Transfer counts: 2 transferable; 2 partly; 3 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**. Item 5: seven rules with two duplicates. Item 9: repeated three-question limit plus the 2-minute proposal repeated across three files.

### 090 self-descriptiveness

**Description and boundary:** In-context state and action explanation versus timing, standalone explanation and backend diagnosis matches the map. Both guard siblings are in Use when. The Ask clause drops the timing branch. The trigger "name this record" is ambiguous: it can be read as a naming or readability request.

**Repository actions and design depth:** State/view matrix, guard-derived disabled reasons and pending/confirmed cues are concrete UI code work. No sketch shows deriving the label and the guard from the same state function, which is the core recommendation (rule 1).

**Worked example:** Five source states with exact view strings and expected inferences are filled. The table shows only the corrected view. There is no "before" output (for example, Submit disabled with no reason, or "Submitted" shown while pending) and therefore no failing case with outputs. The stale-label case is prose only.

**Three weakest passages:**

- `references/worked-example.md`: "| Source state / event | View output | Available action and expected inference |" - Only the target outputs; without the original view the remediation cannot be compared.
- `SKILL.md` description: "name this record" - The trigger suggests renaming (readability) rather than showing object identity at the point of action.
- `references/worked-example.md`: "Retry only under the real retry policy" - Leaves the failed-state next action unfilled; acceptable as a limit, but the expected inference is undecidable from the fixture.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do derive status wording from the state that authorizes its available actions; an optimistic label can tell users a draft is saved while the action still uses unsaved data. | comprehensibility | Specific | A standalone explanation has no live action authorization to stay aligned with. |
| 2. Do show a disabled action's actual unmet precondition nearby; a generic unavailable label cannot tell the user what the current state permits them to change. | communicativeness | Specific | Timing of feedback is not the point-of-use precondition. |
| 3. Do identify the affected object or scope where actions appear; a clear action verb attached to stale record context can explain the wrong operation to the user. | comprehensibility | Specific | Object binding at the control is local. |
| 4. Do name the effect users are choosing, not just the navigation step; a Continue label cannot explain a commit or submission that changes the object's state. | comprehensibility | Partly | Word meaning is comprehensibility's; tying the label to a state effect is local. |
| 5. Do distinguish initiated, pending, and confirmed results in the view; a click alone cannot supply the completion evidence that a success label implies. | communicativeness | Transferable | Pending-versus-confirmed feedback is communicativeness's core question too, and understandability rule 1 states the same separation. |
| 6. Don't collapse states with different next actions under one friendly label; apparent simplicity can hide the condition needed to infer a permitted next step. | comprehensibility | Specific | State-to-next-action mapping exists only in an interface state. |

Transfer counts: 1 transferable; 1 partly; 4 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **19/20**. Item 9: repeated three-question limit.

### 106 understandability

**Description and boundary:** Whole-system causal model versus one explanation, reading flow and topic breadth matches the map. The description Ask "Before routing comprehension requests, Ask the user" addresses a routing step the contract says hosts do not have ("Agent hosts load a skill from its description and have no separate 'ask' choice"), and it drops the missing-topics branch. The Use when section routes to learnability, trainability and debuggability, but not to comprehensibility or comprehensiveness, the two siblings the guard names.

**Repository actions and design depth:** Writer/reader tracing, explicit intermediate states and causal prediction questions are concrete docs actions grounded in source reading. The compact source outline in the example is the batch's only sketch-like artifact.

**Worked example:** Best in the batch for filled inputs: source outline, four checkpoints with existing state and non-conclusions, and three questions with keys. The failing model ("A diagram saying API -> worker -> ready") is named but its wrong predictions are not written out against the key, so the before/after is described rather than shown.

**Three weakest passages:**

- `SKILL.md` description: "Before routing comprehension requests, Ask the user: whole-system relationships or one explanation?" - Addresses a host routing step that does not exist, and is two-way while the routing question is three-way.
- `SKILL.md` Use when / Don't use when: routes to `learnability`, `trainability`, `debuggability` - Neither guard sibling is present, so the handoff cannot fire.
- `references/worked-example.md`: "teaches wrong predictions at the missing-handoff and pre-ready-write checkpoints." - The wrong predictions are asserted but not listed as failing answers against the key.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do separate accepted requests from completed business results in the model; merging them teaches a false prediction at every asynchronous handoff. | self-descriptiveness | Transferable | Self-descriptiveness rule 5 states the same initiated/pending/confirmed separation. |
| 2. Do connect each important state change to its actual writer and consumer; component names alone cannot explain who makes an outcome authoritative. | comprehensibility | Partly | Binding actors is comprehensibility rule 1's technique; system-level state authority is local. |
| 3. Do include a failure or interrupted edge for the selected path; a success-only story can leave readers predicting completion after work never reached its owner. | comprehensibility | Partly | Comprehensibility's excluded case plays the same role; failed handoff in a system path is local. |
| 4. Do reconcile narrative and diagram against the same source revision; explaining proposed ownership as current behavior produces a coherent but false mental model. | traceability | Partly | Revision binding is traceability's question; the intended-versus-actual mental model is local. |
| 5. Don't add every module merely to make the diagram comprehensive; retain the boundaries needed for the audience's causal questions instead of hiding them in box count. | comprehensiveness | Specific | It rejects breadth as the acceptance measure, which is the boundary itself. |

Transfer counts: 1 transferable; 3 partly; 1 specific.

**Rubric:** 1:1, 2:2, 3:1, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **16/20 (below 17)**. Item 1: description Ask clause addresses a non-existent host routing step. Item 3: guard handoff targets missing. Item 5: only one specific rule. Item 9: repeated three-question limit.

## Routing probes

These are manual semantic probes, not measured routing accuracy.

| Realistic prompt | Best fit / tie | First question and reason |
| --- | --- | --- |
| "make this easier to understand" | 023 / 106 / 078 unresolved | Ask the user: one explanation's meaning, the whole-system model, or reading effort? |
| "this doc is too long" | 025 tentative; 078 possible | Ask the user: remove unnecessary material, or reorder for easier reading? |
| "users can't tell if it saved" | 090 tentative; communicativeness possible | Ask the user: missing state cue in the view, or a late/absent notification? |
| "I can't read this label" | 060 / 078 unresolved | Ask the user: glyph recognition under display conditions, or wording/organization? |
| "explain how these services fit together" | 106 | Ask the user which audience and cross-boundary questions the model must answer. |

## Cross-skill counts, evidence and limitations

- All 34 rules reviewed: 6 transferable, 9 partly, 19 specific. These are editorial judgments, not model evaluations.
- Every illustrative number (0 wrong interpretations, 10% word reduction, 0 transcription errors, 2-minute reading budget, 0 wrong inferences, 3 prediction questions) is labeled and paired with "confirm with the user/stakeholder". No external standard is cited in these six skills, and no invented tool, flag or statistic was found.
- The conciseness counts (36/18) were recomputed with whitespace splitting and match. The readability before/after code was inspected and is semantically equivalent as written. No reader study, rendering or test was executed.

## Fix list

1. **023 comprehensibility, `SKILL.md`, Use when / Don't use when** - Defect: guard alternatives `readability` and `understandability` are absent, so the handoff cannot fire. Severity: must-fix. Fix: add "- Route reading effort, naming or ordering to `readability` and a whole-system causal model to `understandability`; this skill accepts one explanation's meaning."
2. **025 conciseness, `SKILL.md`, Use when / Don't use when** - Defect: guard alternatives `readability` and `comprehensiveness` are absent. Severity: must-fix. Fix: add "- Route easier reading flow without removing material to `readability`, and absent subject matter to `comprehensiveness`."
3. **106 understandability, `SKILL.md`, Use when / Don't use when** - Defect: guard alternatives `comprehensibility` and `comprehensiveness` are absent. Severity: must-fix. Fix: add "- Route one unclear explanation to `comprehensibility` and missing documentation topics to `comprehensiveness`; a correct model is about relationships, not breadth."
4. **060 legibility, `SKILL.md`, Use when / Don't use when** - Defect: the guard's "aesthetic appeal" answer has no target. Severity: must-fix. Fix: add "- Route visual appeal of a font or layout to `attractiveness`; preference does not show symbol recognition."
5. **106 understandability, `SKILL.md` description, "Before routing comprehension requests, Ask the user: whole-system relationships or one explanation?"** - Defect: addresses a host routing step that the contract says does not exist, and omits the missing-topics option. Severity: must-fix. Fix: replace with "Ask the user if the gap is the system model, one explanation, or missing topics." (or delete the clause, since the body guard asks). Keep the description at 350 characters or fewer and rebuild the index.
6. **023 comprehensibility, `SKILL.md` description, "Ask the user: misunderstood meaning, reading flow, or missing topics?"** - Defect: disagrees with the routing question's whole-system option. Severity: must-fix. Fix: change to "Ask the user: one explanation's meaning, reading flow, or the whole-system model?" and rebuild the index.
7. **060 and 090 descriptions, Ask clauses** - Defect: two-way Ask clauses drop a routing-question option (060 drops aesthetic appeal, 090 drops feedback timing). Severity: should-fix. Fix: make each three-way to match the routing question, or delete it.
8. **023 comprehensibility, `references/worked-example.md`, answer-key table** - Defect: no failing case; the original text is never tested against the key. Severity: should-fix. Fix: add the column "Answerable from original 'Approval expands visibility.'?" with values No / No / Partly (adds visibility, to whom unstated) / No. That shows the before failure and the after fix.
9. **060 legibility, `references/worked-example.md`, "Record the actual display/medium, font used, scaling, background, and audience context"** - Defect: named inputs are unfilled, and there is no before/after remediation. Severity: should-fix. Fix: add a fixture line with fictional conditions (for example "Condition A: kiosk display, identifier style S1, 100% scaling, dark background") and two rows: "Before (style S1): viewer writes `asset_00Il`." "After (style S2 with distinct zero and lowercase-l forms, fictional): viewer writes `asset_O0Il`; full suffix visible." Do not name a real font.
10. **060 legibility, `references/design-patterns.md`** - Defect: no intervention sketch, so an agent knows how to test but not what to change. Severity: should-fix. Fix: add a short pseudocode/style sketch "identifier-style: monospace family with distinguishable 0/O and l/I glyph forms; verify the delivered glyph, not the declared family", with no real font names or numeric thresholds.
11. **078 readability, `SKILL.md` Rules of thumb (7 bullets)** - Defect: exceeds the 4-6 contract; rules 1 and 7 duplicate conciseness rule 5 and comprehensibility rule 2. Severity: should-fix (pilot: needs user authorization to edit). Fix: drop rule 7, which belongs to comprehensibility, and fold rule 1's abbreviation clause into the Failure modes item "Shortening names while increasing the glossary knowledge", leaving 5 rules.
12. **078 readability, `references/calculation-example.md`** - Defect: no failing case. Severity: should-fix (pilot). Fix: add a rejected candidate "`return subtotal + delivery_fee - discount_amount`". Mathematically the result is the same, but the example should state that the changed evaluation order can give a different result for floating-point values or overloaded operators, so it is not a readability-only edit. A simpler alternative is a reader answer key entry showing a wrong answer under the original one-liner ("discount applied per item").
13. **025 conciseness, `references/worked-example.md`, "The illustrative counts are 36 before and 18 after, removing 18 words; confirm with the user/stakeholder."** - Defect: measured literal counts are labeled illustrative, and the decision against the 10% target is never stated. Severity: should-fix. Fix: change to "Whitespace-separated counts are 36 before and 18 after (50% fewer); this meets the illustrative 10% target, which still needs confirmation with the user/stakeholder."
14. **090 self-descriptiveness, `references/worked-example.md`, state/view table** - Defect: no "before" view, so there is no failing case with outputs. Severity: should-fix. Fix: add a column "Original view" with values such as `Submit` (disabled, no reason) / `Submit` / `Submitted` (while pending) / `Submitted` / `Error`, and mark rows 1, 3 and 5 as failing inferences.
15. **106 understandability, `references/worked-example.md`, "teaches wrong predictions at the missing-handoff and pre-ready-write checkpoints"** - Defect: wrong predictions are asserted, not shown. Severity: should-fix. Fix: add the two rows "With API -> worker -> ready diagram: reader predicts ready after accepted(job-mint) (key: No)" and "reader predicts ready when artifact exists (key: No, record queued)."
16. **090 self-descriptiveness, `SKILL.md` description, trigger "name this record"** - Defect: ambiguous with renaming (readability). Severity: note. Fix: replace with "show which record this action affects".
17. **025 conciseness, `SKILL.md` description, "recognizing characters (see legibility)"** - Defect: a weak Not-for slot while the nearer `comprehensibility` boundary is omitted. Severity: note. Fix: replace with "missing concepts (see comprehensibility)".
18. **All six skills, `SKILL.md` Specify step, second "ask at most three questions"** - Defect: the limit is stated twice in one step. Severity: should-fix (078 is a pilot). Fix: shorten the shared sentence to "State every assumption and proposed default to the user before building; stop for the user's reply only when a decision goes beyond the smallest version."
19. **Rules ownership across 023/025/078/090/106** - Defect: duplicate rules with no owner: synonym substitution (078 r7 / 023 r2), abbreviations (078 r1 / 025 r5), accepted-versus-confirmed (090 r5 / 106 r1), actor binding (023 r1 / 078 prose pattern). Severity: should-fix. Fix: keep each rule in one owner (synonym -> 023, abbreviation -> 025, pending/confirmed -> 090, accepted/completed at system level -> 106 reworded as "name the component that makes the result authoritative") and move the other copy to Verification or delete it.
20. **023, 025, 090, 106 `references/design-patterns.md`** - Defect: bullet lists instead of the contract's decision table (observed evidence -> intervention -> verify), and no sketch where one applies. Severity: should-fix. Fix: convert each to a 4-column table. Add a sketch to 090 (one `view_for(state)` function returning label, enabled flag and reason from the same guard) and to 106 (a writer/reader ownership table for the path). Keep each guide at 80 lines or fewer.

# Batch 5 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 5 in nfr-list.json (012 attractiveness, 018 communicativeness, 024 comprehensiveness, 059 learnability, 061 likeability, 103 trainability, 108 usability), every file under their `references/`, and the matching `evals/NNN-slug.json`. CONTRIBUTING.md, the quality rubric, the disambiguation map and the standards allowlist provide the contract; batch-9-audit.md was used only as a format model. No other review file was read as evidence. The audited text is the current working tree, which contains uncommitted SKILL.md edits relative to the last commit; findings apply to that text. This is an agent review, not an independent human or blinded evaluation. No skill, catalogue, index, validator or threshold was changed.

- **Three Clarify hand-offs cannot complete as written.** Each Clarify step tells the agent to hand off "if the answer names a sibling in Use when / Don't use when", but the sibling that the routing question offers is absent from that section in three skills: Communicativeness offers "interpretation of an explanation" with no `comprehensibility` route; Comprehensiveness offers "is a passage unclear, or is the system model unexplained" with neither `comprehensibility` nor `understandability` routed; Usability offers "subjective response after interaction" with no `likeability` route. The eval near-miss siblings for all three are exactly the missing names. The guard sentence itself is correct in all seven skills; the defect is the missing target list.
- **Communicativeness lacks its closest boundary.** `visibility`'s description says "Not for ... notifying users (see communicativeness)", and Communicativeness's own description asks "notifications vs visible status", yet neither its description nor Use when / Don't use when points to `visibility`. Three of its six rules transfer unchanged to status exposure.
- **Worked examples are protocols more than filled examples.** Unlike the contract ("Show a failing case and one before/after remediation with actual fixture inputs and outputs"), Attractiveness collects no responses and shows no render, Likeability has scripted rows but no Original-to-Candidate remediation, Comprehensiveness never writes the proposed discussion, and Communicativeness and Usability show only the candidate behaviour without the original failing trace. Two examples are internally defective: Learnability's two-row fixture cannot discriminate the wrong (status-only) filter from the correct conjunction by selected rows, and Trainability's assessment key (`archived` corrected to `sales`) cannot be derived from any input the learner is given, while the specification promises "2 changed-instance assessment cases" and only one is filled.
- **Subjective-response skills leave the whole decision rule as a placeholder.** Attractiveness and Likeability specify `{confirmed_visual_response_rule}` / `{confirmed_subjective_response_rule}` and "no winning cutoff is assumed". This is honest, but neither proposes even a labeled illustrative comparison rule, so the specification pattern cannot be executed without a further round trip; the contract asks for labeled illustrative defaults when the user gives no numbers.
- **Specify steps carry a duplicated question budget.** Every batch-5 Specify step has its own "Ask at most three groups ..." sentence and then the shared "ask at most three questions" sentence. The two say the same thing in different words; one should go.
- **Transfer test.** Of 39 rules, 14 are transferable, 12 partly, 13 specific (counts by skill below). Communicativeness (3 transferable) and Learnability (3 transferable, largely duplicating Trainability's rules) are weakest.

## Structure and description measurements

Measured with a script over the working tree. Line counts include blank lines; body excludes frontmatter; combined is the full SKILL.md plus all its references. Description characters are counted after folding the block scalar into one line. These are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 012 attractiveness | 326 | 124 / 129 | design-patterns.md: 35; worked-example.md: 36 | 200 | 5 / 6 / 4 |
| 018 communicativeness | 350 | 132 / 137 | design-patterns.md: 35; worked-example.md: 36 | 208 | 6 / 7 / 5 |
| 024 comprehensiveness | 297 | 126 / 131 | design-patterns.md: 35; worked-example.md: 36 | 202 | 5 / 6 / 4 |
| 059 learnability | 294 | 131 / 136 | design-patterns.md: 35; worked-example.md: 40 | 211 | 6 / 7 / 5 |
| 061 likeability | 337 | 127 / 132 | design-patterns.md: 35; worked-example.md: 42 | 209 | 5 / 7 / 4 |
| 103 trainability | 339 | 132 / 137 | design-patterns.md: 35; worked-example.md: 41 | 213 | 6 / 8 / 5 |
| 108 usability | 341 | 139 / 144 | design-patterns.md: 35; worked-example.md: 37 | 216 | 6 / 8 / 6 |

All descriptions are within 60-350 characters (Communicativeness is exactly at the limit). Every design reference is exactly 35 lines with four use-when / trade-off / verify blocks; this uniform shape is visible templating but each block has substantive content. Validation of ids 12,18,24,59,61,103,108 reported 0 errors; that does not test the hand-off defect above.

## Per-skill findings

Quotes join wrapped source lines with single spaces. Transferable means the whole bullet could serve the named sibling unchanged; Partly means the technique transfers but the acceptance framing would need changing; Specific means the sibling has a different acceptance question.

### 012 attractiveness

**Description and boundary:** Clear what/when, three natural triggers, an "Ask the user" sentence and three Not-for pointers. The Clarify guard ("Is acceptance visual appeal, subjective response after interaction, or ability to recognize characters?") is correct, and both siblings it offers (`likeability`, `legibility`) are listed in Use when / Don't use when. `usability` appears in the description but not in Use when; the guard does not offer it, so this is cosmetic.

**Repository actions and design depth:** An agent can produce content-matched variant renders, a visual-dimension ledger and a preservation check against existing recognition tests. It cannot decide anything from the output without a user-supplied acceptance rule, because none is proposed even illustratively. The design reference has no code or config sketch (it is not a decision table), so actual theme/CSS changes are left entirely to the agent.

**Worked example:** Inputs (two jobs, two candidates, preserved status text and actions) are filled. There are no renders, no response rows, and the only failing case is conditional ("If its failed status becomes recognizable only on hover"). No before/after remediation is shown. No unsupported causal claim; the example correctly says a preference for Soft "would support that bundle only".

**Three weakest passages:**

- `SKILL.md`: "`{variant}` shall meet `{confirmed_visual_response_rule}` using `{anchored_question}`" - The entire acceptance decision is a placeholder and Specify explicitly assumes no rule, so the pattern is not executable until a second user exchange.
- `references/worked-example.md`: "| Response | Not yet collected | Not yet collected | No declared winner |" - The example never shows the evidence ledger it teaches; there is no response distribution to interpret.
- `references/worked-example.md`: "If its failed status becomes recognizable only on hover, reject that regression" - The failing case is hypothetical; no before/after rendered state shows the regression and its repair.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do ask about appearance before task interaction when isolating visual appeal; a frustrating task otherwise contaminates the aesthetic judgment being accepted. | likeability | Specific | Likeability deliberately collects after interaction; the ordering rule is the inverse there. |
| 2. Don't infer visual appeal from a contrast or transcription pass; those establish recognition evidence, not whether the audience likes the composition. | legibility | Specific | Legibility accepts exactly that evidence; the rule rejects it only for an aesthetic question. |
| 3. Do compare the same populated state for aesthetic choices; empty placeholders can make a layout seem attractive while its actual content changes the composition. | usability | Partly | Matched populated state is a shared comparison safeguard; the "seem attractive" framing is aesthetic. |
| 4. Don't choose a visual winner from completion speed; faster interaction can coexist with a less appealing style and answers a different acceptance question. | usability | Specific | Usability accepts completion evidence; this is the mirror of its rule 6, not a copy. |
| 5. Do retain opposing visual preferences by audience/context; averaging away a disliked variant's audience is not evidence that its appearance suits them. | likeability | Transferable | Likeability must equally retain opposing sentiment by audience instead of a single favorable aggregate. |

Transfer counts: 1 transferable; 1 partly; 3 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=1, 5=2, 6=2, 7=2, 8=2, 9=1, 10=1; total 17/20.
- 4: the decision rule is wholly unproposed, so the pattern is measurable only after the user supplies it.
- 9: Specify repeats the three-question budget twice.
- 10: the reference holds a protocol, not a filled example with responses and a before/after.

### 018 communicativeness

**Description and boundary:** Triggers are natural and the timing focus is clear. The description's own Ask sentence ("notifications vs visible status") names the `visibility` boundary, but neither the Not-for clause nor Use when points to `visibility`, although `visibility` points back here. The Clarify guard ("Is the gap message timing in an interaction, current-state context, or interpretation of an explanation?") is correct for the skill, but its third branch has no hand-off target: `comprehensibility` is named in the Definition and description and is the eval near-miss sibling, yet is missing from Use when / Don't use when.

**Repository actions and design depth:** Strong and concrete: event/message matrix, task-correlated monotonic outcome, persistent retrieval point and delivery retry without re-running the business operation. An agent can change notification handlers, add task-keyed precedence and add a history view from this. No code sketch shows the monotonic precedence check, which is the most error-prone piece.

**Worked example:** Six-row event trace with carried task state, a negative failure trace and a replay check. It shows only the candidate behaviour: there is no original failing trace (for example, a toast-only completion lost when the user left) and so no before/after remediation. The 5-second timing is labeled illustrative with confirmation.

**Three weakest passages:**

- `SKILL.md` Clarify: "if the answer names a sibling in Use when / Don't use when, hand off to that skill" - For the "interpretation of an explanation" answer there is no listed sibling, so the hand-off cannot execute.
- `SKILL.md` Use when: "Route a static action's unexplained availability to `self-descriptiveness`." - The nearest boundary (`visibility`, status exposure) is never routed although the description's own Ask sentence raises it.
- `references/worked-example.md`: "| Request accepted | Export requested; preparing result | export-amber pending |" - The trace starts from the repaired design; no original defect output is shown to remediate.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do distinguish request acceptance from task completion in user messages; an immediate receipt must not consume the later completion feedback obligation. | visibility | Transferable | A status display equally must not show accepted work as complete. |
| 2. Do correlate visible feedback with the exact task, not just the active screen; a delayed result for an earlier task can otherwise instruct the wrong next action. | visibility | Transferable | Status shown for the wrong job is the same defect in status exposure. |
| 3. Don't let late progress replace a terminal message; the user would lose the decision-relevant outcome even though every event was technically delivered. | visibility | Transferable | Out-of-order progress overwriting a terminal status is equally wrong on a status page. |
| 4. Do give missed transient feedback an agreed retrieval point; a toast's lifetime is not a guarantee that a returning user can learn the outcome. | visibility | Partly | Persistent status overlaps, but retrieval after a missed message is a message-lifecycle concern. |
| 5. Don't turn duplicate delivery into duplicate next-action prompts; keep a stable outcome reference so replay does not suggest that the task itself happened again. | observability | Specific | Notification replay semantics belong to the message exchange, not to diagnostic signals. |
| 6. Do test what information arrives before the user must choose the next action; a correct message delivered after that choice does not satisfy its communication purpose. | visibility | Partly | "At the needed point" is also visibility's criterion; the decision-timing framing is closer to this skill. |

Transfer counts: 3 transferable; 2 partly; 1 specific.

**Rubric:** 1=1, 2=2, 3=1, 4=2, 5=1, 6=2, 7=2, 8=2, 9=1, 10=1; total 15/20 (below the 17/20 threshold).
- 1: the closest sibling `visibility` is not pointed to.
- 3: the Clarify hand-off for one offered branch has no target.
- 5: half of the rules transfer unchanged to `visibility`.
- 9: duplicated three-question budget.
- 10: no before/after remediation in the example.

### 024 comprehensiveness

**Description and boundary:** Good triggers and three correct Not-for pointers; no Ask sentence (acceptable). The Clarify guard ("Are subject areas missing, is a passage unclear, or is the system model unexplained?") is correct, but Use when / Don't use when routes only `completeness` and `conciseness`; the two siblings the guard offers (`comprehensibility`, `understandability`, also the eval near-miss siblings) are absent, so the hand-off cannot complete. The guard also does not offer `completeness`, which the description names first; "subject areas missing" can be read as a completeness question, so the guard should distinguish "missing from a fixed list" explicitly.

**Repository actions and design depth:** The question-to-subject map, contrasting journeys, discoverability check and exclusion ledger are concrete documentation outputs. There is no sketch of the map's record format, so two agents would produce different artifacts.

**Worked example:** Fixture (job, input, two audiences, four reader questions) is filled and the unknown restart semantics are handled honestly as an owned gap. The proposed output column contains instructions ("Explain accepted/rejected result meanings") rather than the actual added discussion, so no before/after text is shown.

**Three weakest passages:**

- `SKILL.md` Clarify: "Are subject areas missing, is a passage unclear, or is the system model unexplained?" - Two of three answers name siblings that Use when / Don't use when never routes.
- `references/worked-example.md`: "| Which data was accepted? | Result interpretation | Missing subject | Explain accepted/rejected result meanings |" - The remediation is described, not written; a reviewer cannot check that it supports the mapped decision.
- `SKILL.md` Specification patterns: "to `{decision_support_depth}`, verified by" - Depth is the hardest judgment in this skill and is left as an unexplained placeholder, without a labeled illustrative criterion.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do derive subject breadth from reader decisions rather than the existing table of contents; auditing only current headings cannot reveal an omitted domain. | completeness | Specific | Completeness checks a given closed set; open discovery from reader decisions is this skill's question. |
| 2. Don't credit a topic heading as coverage when it contains no explanation for the mapped reader decision; breadth counts subjects addressed, not labels displayed. | completeness | Transferable | An empty heading also fails to satisfy a required item in a fixed inventory. |
| 3. Do inspect an audience's handoff and recovery questions when the guide only describes setup; repeating setup details does not fill those missing subject areas. | completeness | Partly | Recovery content may be on a required list, but searching for unlisted domains is breadth discovery. |
| 4. Do preserve justified subject exclusions beside the coverage map; unexplored domains must not silently become claims that no audience needs them. | completeness | Transferable | Predeclared, reasoned exclusions are a shared safeguard that a completeness check needs unchanged. |
| 5. Don't use page count as breadth evidence; a long treatment of the happy path can leave every recovery and responsibility question unanswered. | conciseness | Partly | Length-is-not-evidence transfers in inverse form; the breadth framing is specific. |

Transfer counts: 2 transferable; 2 partly; 1 specific.

**Rubric:** 1=2, 2=2, 3=1, 4=2, 5=1, 6=2, 7=2, 8=2, 9=1, 10=1; total 16/20 (below threshold).
- 3: broken hand-off for two of three guard answers.
- 5: two of five rules are shared safeguards.
- 9: duplicated three-question budget.
- 10: example never writes the remediated discussion.

### 059 learnability

**Description and boundary:** Clear triggers; Not-for trainability and usability match the disambiguation map. The third pointer, "reading flow (see readability)", is not a near sibling for acquisition and spends characters that could state the trainability boundary more sharply. The Clarify guard ("Are people acquiring ability through product use, receiving structured training, or simply trying to complete the task?") is correct and both offered siblings are listed.

**Repository actions and design depth:** Concrete: initial/practice/probe separation, answer leakage checks, embedded decision cues. An agent can change hint/onboarding code and fixtures from this. The "Check onboarding code cannot pre-complete the assessed outcome" verification is a real, code-level check.

**Worked example:** The two-record fixture is filled, but it cannot discriminate the defect the example names. With only `item-slate` pending, "all pending items" and "pending AND self" select the same row; with only `item-amber` completed and owned by teammate-mint, "completed" alone, "owner teammate-mint" alone and the conjunction all select the same row. Only the saved predicate distinguishes them, while the example says "Verify actual saved predicates and selected rows". The failing case (overlay preselection) is conditional, with no before/after trace.

**Three weakest passages:**

- `references/worked-example.md`: "| Practice | Same decision on synthetic set | Record whether the cue was opened | Correct conjunction, not all pending items |" - In this fixture "all pending items" is exactly `item-slate`, so the row oracle cannot detect the wrong filter.
- `references/worked-example.md`: "If the overlay preselects both predicates, the user has not demonstrated choosing them." - A hypothetical failing case with no recorded before/after attempt.
- `SKILL.md` Rules: "Don't credit a copied practice answer as transfer; change the task instance while holding the acquired skill demand stable." - Near-verbatim duplicate of Trainability rule 2; the learnability-specific point (no lesson supplied the answer) is missing.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do inspect what users discover before a walkthrough supplies the procedure; teaching the answer can conceal whether ordinary product use permits acquisition. | trainability | Specific | Trainability deliberately supplies the procedure; discovery before teaching is this skill's question. |
| 2. Don't credit a copied practice answer as transfer; change the task instance while holding the acquired skill demand stable. | trainability | Transferable | Trainability rule 2 states the same requirement for its assessment. |
| 3. Do record hint use against each attempt instead of erasing failed starts; the independence claim depends on what support the learner actually received. | trainability | Transferable | Trainability equally separates instructor hints from unaided work (its rule 6). |
| 4. Do place discovery cues where newcomers first choose between task alternatives; a detached course is not a repair for an unexplained first-use product decision. | usability | Partly | In-flow cues also reduce task errors; the first-use acquisition framing is specific. |
| 5. Don't infer retained ability from an immediate repeat; any later-use claim needs a separately agreed interval and a probe after it. | trainability | Transferable | Training retention claims need the same delayed probe. |
| 6. Do distinguish domain knowledge from product exposure when choosing first-use trials; requiring expert inference can hide the product discovery barrier for genuine newcomers. | trainability | Partly | Prerequisite accounting transfers; the product-discovery framing does not. |

Transfer counts: 3 transferable; 2 partly; 1 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=1, 6=2, 7=2, 8=2, 9=1, 10=1; total 17/20.
- 5: half the rules transfer unchanged to Trainability.
- 9: duplicated three-question budget.
- 10: example fixture cannot discriminate the named failure by rows.

### 061 likeability

**Description and boundary:** Clear; the Ask sentence states the three-way ambiguity. The Clarify guard ("Is acceptance subjective response after use, static visual appeal, or achieved task outcomes?") is correct; `attractiveness` and `usability` are listed. `learnability` appears in the description only (not offered by the guard; cosmetic).

**Repository actions and design depth:** Complaint-to-flow tracing and changing the named interaction moment are concrete product changes. The anchored question and 5-point scale are labeled illustrative. As in Attractiveness, no illustrative comparison or decision rule is proposed.

**Worked example:** Better than Attractiveness: two scripted evidence rows (success with negative response; failure with positive response) demonstrate the dual ledger, and the authorization-check caveat is a good negative. There is no Original-to-Candidate remediation with values, and the comparison table holds only "Collect neutral response".

**Three weakest passages:**

- `SKILL.md` Specification patterns: "shall meet `{confirmed_subjective_response_rule}` under `{anchored_question_and_conditions}`" - No labeled illustrative rule is offered, so the pattern is not executable on first contact.
- `references/worked-example.md`: "| Post-task feeling | Collect neutral response | Same question | Subjective evidence |" - The comparison table shows what to collect, not a filled before/after comparison.
- `SKILL.md` Rules: "Do ask about the experienced interaction before naming a proposed redesign; soliciting approval of the author's solution contaminates the sentiment baseline." - A generic non-leading-question safeguard that Attractiveness needs unchanged.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Don't infer positive experience from repeated visits or completed tasks; required use can coexist with an explicitly disliked interaction. | usability | Specific | Usability accepts completion; rejecting it as sentiment evidence is this skill's question. |
| 2. Do preserve negative sentiment beside successful task evidence; changing a user's answer to agree with the outcome erases the property being evaluated. | attractiveness | Partly | Retaining opposing responses transfers; the sentiment-versus-task ledger is specific. |
| 3. Do ask about the experienced interaction before naming a proposed redesign; soliciting approval of the author's solution contaminates the sentiment baseline. | attractiveness | Transferable | Visual-appeal prompts must equally avoid soliciting approval of the author's design. |
| 4. Don't blend screenshot preference into post-task sentiment; an attractive surface may leave the actual interaction disliked for entirely different reasons. | attractiveness | Specific | Mirror of Attractiveness rule 1; each rejects the other's evidence. |
| 5. Do retain the moment and reason attached to a preference, not just its rating; changing an unrelated step cannot substantiate the proposed explanation for that preference. | attractiveness | Partly | Retaining reasons transfers; tying them to interaction moments is specific. |

Transfer counts: 1 transferable; 2 partly; 2 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=1, 5=2, 6=2, 7=2, 8=2, 9=1, 10=1; total 17/20.
- 4: decision rule wholly unproposed.
- 9: duplicated three-question budget.
- 10: no before/after comparison in the example.

### 103 trainability

**Description and boundary:** Strong triggers ("people finish the course but cannot do the job"). The Clarify guard ("Is there a structured teaching intervention, learning through product use, or a documentation coverage question?") is correct; both offered siblings are listed. `usability` appears only in the description (cosmetic).

**Repository actions and design depth:** Very concrete: objective-to-assessment mapping, resettable sandbox with post-reset inspection, version-binding of lessons and keys. An agent can build fixtures, a reset script and an answer key from this.

**Worked example:** The contract and two cases are filled, but the assessment key is not derivable: practice "corrects it to `operations`" and assessment "corrects it to `sales`", yet nothing in the record, the rejection reason or the source tells the learner which allowed category is correct. A learner who chooses `operations` for `import-mint` has applied the taught skill and would be scored wrong. The specification example asks for "2 changed-instance assessment cases" but only one assessment case exists. The reset failure is conditional, without before/after state.

**Three weakest passages:**

- `references/worked-example.md`: "Assessment starts with unsupported `archived`; its key corrects it to `sales`." - The key depends on information absent from the fixture, so the assessment measures guessing, not the taught decision.
- `references/worked-example.md`: "Use 2 changed-instance assessment cases with contrasting category corrections." - Only `import-mint` is defined; the second case is missing.
- `references/worked-example.md`: "If reset leaves an already accepted assessment result, a learner could point to it without doing the recovery work." - The reset defect is hypothetical; no before/after fixture state is shown.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do map each lesson objective to a separately assessed task decision; covering slides about a concept cannot substitute for demonstrating the taught skill. | learnability | Specific | Learnability has no lesson objectives; mapping instruction to assessment is training-specific. |
| 2. Don't reuse a guided exercise's exact answer as the independent assessment; the learner can reproduce the lesson without acquiring its decision skill. | learnability | Transferable | Learnability rule 2 states the same changed-instance requirement. |
| 3. Do reset exercise state and verify the next learner's starting conditions; inherited completed work can produce a false training pass without any learner action. | repeatability | Partly | Reset-boundary technique transfers; per-learner sandbox isolation is training-specific. |
| 4. Do tag instruction and answer keys with the product behavior they teach; a polished obsolete lesson trains a decision the current system rejects. | comprehensiveness | Partly | Documentation drift applies to guides too; answer-key binding is training-specific. |
| 5. Don't count attendance, page views, or quiz recall alone as task-skill evidence when the objective is performing a repository or operational workflow. | learnability | Specific | Attendance and quiz recall exist only for an instructional intervention. |
| 6. Do separate instructor hints from assessed unaided work; a facilitator's successful diagnosis must not be credited as the trainee's acquired skill. | learnability | Transferable | Learnability rule 3 and Usability rule 4 apply the same assistance accounting. |

Transfer counts: 2 transferable; 2 partly; 2 specific.

**Rubric:** 1=2, 2=2, 3=2, 4=2, 5=1, 6=2, 7=2, 8=2, 9=1, 10=1; total 17/20.
- 5: two rules duplicate Learnability's.
- 9: duplicated three-question budget.
- 10: example key not derivable and promised second case missing.

### 108 usability

**Description and boundary:** Good triggers; the Ask sentence offers four options including "appearance", while the Clarify guard ("Is acceptance current task completion, ability learned through use, or subjective response after interaction?") offers three. The guard is correct for the skill, but its "subjective response after interaction" branch has no target: `likeability` (the eval near-miss sibling) and `attractiveness` are named in the description and Definition but are missing from Use when / Don't use when.

**Repository actions and design depth:** Concrete and code-facing: authoritative result oracle, preserving valid input on a field error, mistake-to-correction through final state, assistance classification. The `correctness` routing bullet usefully prevents cosmetic rewrites of real behaviour defects.

**Worked example:** Recipient, mistaken team, empty subject and valid body are filled; the trace shows correction to `team-slate` and checks no dispatch to `team-amber`. Only the candidate behaviour is shown; there is no original failing trace (for example, body lost on subject error), so the before/after is implicit. "Critical" in the 0-error target is never defined for this scenario.

**Three weakest passages:**

- `SKILL.md` Clarify: "or subjective response after interaction?" - The answer names a sibling that Use when / Don't use when never routes.
- `SKILL.md` Specify: "Trial: 0 unrecovered critical task errors across the agreed synthetic scenarios," - Labeled illustrative, but which errors are "critical" is left open, and the example never classifies wrong-recipient dispatch, so the trial could pass vacuously.
- `references/worked-example.md`: "The candidate shows the chosen team at final review and retains permitted input when subject validation fails." - The original behaviour that failed is not shown, so the remediation has no before state.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do accept the correct task result on the intended object, not a clicked final control; a smooth flow that submits the wrong recipient is still a failed task. | learnability | Transferable | Learnability's done list makes the same oracle demand ("not just a clicked finish button"). |
| 2. Don't remove mandatory review or authorization to improve completion time; bypassing the task's required constraints does not improve its valid completion. | likeability | Partly | Likeability's example makes the same point about praised prompt removal; completion-time framing is specific. |
| 3. Do preserve permitted valid work after correctable input errors; forcing full re-entry adds task effort unrelated to the correction the user needs to make. | learnability | Specific | Work preservation is a task-effort criterion, not an acquisition one. |
| 4. Do distinguish independent, assisted, abandoned, and incorrect task outcomes; facilitator rescue must not disappear inside a nominal completion rate. | learnability | Transferable | Learnability classifies assisted versus independent attempts identically. |
| 5. Do exercise correction from the mistaken selection through the final result; a visible undo affordance is insufficient if the wrong-object effect persists. | correctness | Specific | Error recovery within the task interaction is this skill's acceptance question. |
| 6. Don't infer better task performance from a preference vote or visual refresh; inspect goal outcomes and effort under the stated interaction conditions. | likeability | Specific | Mirror of Likeability rule 1; each rejects the other's evidence. |

Transfer counts: 2 transferable; 1 partly; 3 specific.

**Rubric:** 1=2, 2=2, 3=1, 4=2, 5=2, 6=2, 7=2, 8=2, 9=1, 10=1; total 17/20.
- 3: broken hand-off for the subjective-response branch.
- 9: duplicated three-question budget.
- 10: example lacks the original failing trace.

## Cross-skill counts and limitations

All 39 rules were reviewed: 14 transferable, 12 partly, 13 specific. These are editorial judgments, not empirical model evaluations. Rubric totals: Attractiveness 17, Communicativeness 15, Comprehensiveness 16, Learnability 17, Likeability 17, Trainability 17, Usability 17. Two skills are below the repository's 17/20 threshold; none has a zero.

Every workflow step contains an imperative and an If/then decision; every Clarify step directs reading existing code/docs before specifying. No unlabeled numeric target or unsupported standard citation was found; numbers (5-point scales, 5 seconds, 2 practice opportunities, 3 journeys, 0 errors) are labeled illustrative with confirmation. No skill cites a standard. No runtime, user study or rendering was performed; worked examples remain hypothetical.

## Fix list

1. **Communicativeness, `SKILL.md`, Use when / Don't use when** - The Clarify guard offers "interpretation of an explanation" but no `comprehensibility` route exists, so the hand-off is unexecutable. Severity: must-fix. Fix: add the bullet "- Route the clarity of a separate explanation, such as an error paragraph read on its own, to `comprehensibility`."
2. **Comprehensiveness, `SKILL.md`, Use when / Don't use when** - The guard offers "is a passage unclear, or is the system model unexplained" but neither sibling is routed. Severity: must-fix. Fix: add "- Route an unclear passage whose subject is already present to `comprehensibility`." and "- Route explaining how system components and behaviour relate to `understandability`." Also change the guard question to "Are subject areas missing for the audience, is a required item missing from a fixed list, is a passage unclear, or is the system model unexplained?" and update `routing_question` in `evals/024-comprehensiveness.json` and the routing-guard test expectations together.
3. **Usability, `SKILL.md`, Use when / Don't use when** - The guard offers "subjective response after interaction" but `likeability` is not routed; `attractiveness` (named in Definition and description) is not routed either. Severity: must-fix. Fix: add "- Route how users feel after the interaction to `likeability`, and static visual appeal to `attractiveness`; keep task outcomes here."
4. **Learnability, `references/worked-example.md`, fixture table and "Correct conjunction, not all pending items"** - With one pending and one completed record, single-condition filters select the same rows as the conjunction, so the row oracle cannot detect the named failure. Severity: must-fix. Fix: add rows `item-fern | pending | teammate-mint` and `item-moss | completed | self`. Then pending-only selects item-slate and item-fern, the conjunction selects item-slate only, and in the probe completed-only selects item-amber and item-moss, the owner-only filter selects item-amber and item-fern, and the conjunction selects item-amber only. State the expected selected rows for both the correct and the wrong single-condition filter.
5. **Trainability, `references/worked-example.md`, "Assessment starts with unsupported `archived`; its key corrects it to `sales`." and "Use 2 changed-instance assessment cases"** - The key cannot be derived from the given inputs, and only one assessment case exists. Severity: must-fix. Fix: give each record a source field that determines the category (for example "source document lists department: sales"), state in the contract that the correct category comes from that field, and add a second assessment case (for example `import-birch` with category absent and source department operations), with its key and expected new attempt.
6. **Communicativeness, description and Use when** - Missing `visibility` boundary, although `visibility` points here and this description's Ask sentence raises it. Severity: should-fix. Fix: replace the Not-for clause so the description reads "... Ask the user if notifications vs visible status is unclear. Not for status exposure (see visibility), current-state context (see self-descriptiveness), or one explanation (see comprehensibility)." (350 characters when folded). Add the Use when bullet "- Route keeping current status viewable at a workflow point to `visibility`; keep message delivery and timing here." Rebuild the index.
7. **Batch 5 (all seven), `SKILL.md` Specify** - Each Specify step states the three-question budget twice ("Ask at most three groups ..." and the shared "ask at most three questions"). Severity: should-fix. Fix: keep the skill-specific grouped-question sentence and delete the clause "ask at most three questions, and" from the shared sentence in these seven files, leaving "State every assumption and proposed default to the user before building; stop for the user's reply only when a decision goes beyond the smallest version."
8. **Attractiveness, `SKILL.md` Specify block line "Decision: report response distributions and comments; no winning cutoff is assumed."** - No illustrative decision rule, so the pattern is unexecutable on first use. Severity: should-fix. Fix: change to "Decision (illustrative; confirm with the user/stakeholder): prefer a variant only if, within each named audience, more respondents rate it above than below the original; report distributions, comments and ties; otherwise report no preference."
9. **Likeability, `SKILL.md` Specify block line "Decision: present mixed responses and reasons; no universal positive cutoff assumed."** - Same defect as item 8. Severity: should-fix. Fix: add the same labeled illustrative per-audience comparison rule, applied to post-task responses only, with task outcomes reported beside it.
10. **Attractiveness, `references/worked-example.md`, "| Response | Not yet collected | Not yet collected | No declared winner |"** - No failing case or before/after with values. Severity: should-fix. Fix: add a "Scripted evidence rows, not participant observations" section like Likeability's: a Soft render where `job-amber` failed status shows only on hover (before), the repair restoring the visible status text (after), and three invented response rows showing a split by audience that the decision rule in item 8 reports as no preference.
11. **Likeability, `references/worked-example.md`, comparison table** - No Original-to-Candidate remediation. Severity: should-fix. Fix: add a before row (Original: 4 confirmation prompts during `report-slate` editing, scripted response negative citing "repeated confirmations") and an after row (Candidate: 1 final confirmation, same submitted report, scripted response recorded), marked as invented. Keep the statement that the reason is a possible explanation, not proven causation.
12. **Comprehensiveness, `references/worked-example.md`, "Explain accepted/rejected result meanings"** - The remediation is never written. Severity: should-fix. Fix: add a before excerpt (current guide text: start instructions only) and an after excerpt (2-4 sentences explaining accepted versus rejected rows and where rejected-row reasons are retained, using the example's stated behaviour), and show the map row changing from "Missing subject" to the excerpt's location.
13. **Comprehensiveness, `SKILL.md` pattern `{decision_support_depth}`** - Depth criterion undefined. Severity: should-fix. Fix: after the patterns, add "Illustrative depth test; confirm with the user/stakeholder: a reviewer acting as the audience can answer the mapped question from the cited discussion alone."
14. **Communicativeness, `references/worked-example.md`** - No original failing trace. Severity: should-fix. Fix: add a "Before" table where completion appears only as a transient toast while the user is away and old progress overwrites it, so the returning user sees "preparing result". Then mark the existing table as "After".
15. **Usability, `references/worked-example.md` and Specify "critical task errors"** - No before trace; "critical" undefined. Severity: should-fix. Fix: add a before row ("Submit invalid form | Subject error; report body and team cleared"), and define in the example "critical task error (illustrative; confirm with the user/stakeholder): any dispatch to a team other than the intended one, or loss of the report body".
16. **Communicativeness, `SKILL.md` Rules 1-3** - These transfer unchanged to `visibility`. Severity: should-fix. Fix: reframe them around delivery to a recipient, for example rule 1 "Do send the completion message to the initiating recipient separately from the receipt; an acknowledgement delivered on request must not stand in for the later outcome delivery", and merge rules 2 and 3 into one delivery-precedence rule. Keep 4-6 bullets and move the status-precedence safeguard to Verification.
17. **Learnability, `SKILL.md` Rules 2, 3 and 5** - These duplicate Trainability rules 2 and 6 and its retention limit. Severity: should-fix. Fix: reframe rule 2 as "Don't let product-embedded help contain the practice answer; a cue that names the values replaces discovery through use", move the hint ledger (rule 3) and the retention limit (rule 5) to Verification, and keep rules 1, 4 and 6 plus the reframed rule 2 (4 bullets).
18. **Trainability, `SKILL.md` Rules 2 and 6** - These duplicate Learnability's. Severity: should-fix. Fix: reframe rule 2 as "Don't let the lesson's worked example share the assessment's decisive value; vary the decision input the lesson teaches, not only identifiers", and move rule 6 to Verification.
19. **Comprehensiveness, `SKILL.md` Rules 2 and 4** - Shared safeguards. Severity: should-fix. Fix: move rule 4 (exclusion ledger) into Verification, which already mentions exclusions, and reframe rule 2 as breadth-specific: "Don't count a subject as covered because a sibling artifact exists; credit it only where the audience's guide leads to it."
20. **Attractiveness rule 5, Likeability rule 3, Usability rules 1 and 4** - Transferable. Severity: should-fix. Fix: move Likeability rule 3 (non-leading prompt) to Verification. Reframe Attractiveness rule 5 to the visual dimension ("retain which visual dimensions each audience rejected"). Usability rules 1 and 4 can stay because they carry this skill's central oracle, but say why in the authoring review's transfer counts.
21. **Learnability, `references/worked-example.md`, table followed directly by "The task skill is combining status and owner conditions, then saving the filter."** - With no blank line after the table, that sentence renders as an extra table row. Severity: note. Fix: insert a blank line after the `item-amber` row.
22. **Learnability description "or reading flow (see readability)"** - Not a near sibling. Severity: note. Fix: drop it and use the characters for "Not for courses or exercises (see trainability)".
23. **Attractiveness (usability), Likeability (learnability), Trainability (usability)** - Siblings appear in the description's Not-for but not in Use when / Don't use when. The guards do not offer them, so hand-off is unaffected. Severity: note. Fix: add a one-line route for each, so the body and description agree.

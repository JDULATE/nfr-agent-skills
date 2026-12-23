# Batch 18 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 18 in nfr-list.json (007 affordability, 040 effectiveness, 049 feasibility, 052 functionality, 095 suitability, 112 viability), every file under each skill's `references/`, and the matching `evals/NNN-slug.json`. CONTRIBUTING.md, the quality rubric, the disambiguation map and the standards allowlist supply the contract; `reviews/batch-9-audit.md` was used only as a format model. No other review file was read as evidence. This is an agent review, not an independent human or blinded evaluation. The audit reads the working tree as it stood at audit time; no skill, catalogue, index, validator or threshold was changed.

- **Business-fitness boundaries are drawn by evidence type, and the examples show them.** Affordability compares a recomputed ledger with a cap; Feasibility runs a blocking probe under the hard constraint and reconciles remaining work and capacity; Functionality checks invocable operations and state effects; Suitability runs the existing receiver; Effectiveness reads back the downstream outcome; Viability evaluates a per-cycle value/upkeep/owner gate. Each example keeps capability, fit and outcome claims separate, and each Limits section refuses population, market or causal claims.
- **Two reference defects would give an agent a wrong verdict.** Feasibility's gate sketch has no common-window check, so the worked example's disjoint-window candidate ("the candidate is blocked for amber") would be returned as `supported-under-recorded-assumptions` by the sketch. Viability's value-failure control says "With enabled output unchanged but accepted decisions=[] and upkeep=0", which contradicts the ledger that attributes 2 slots to the legacy layout, and the sketch's first branch (`value_evidence_missing`) could return `decision-required` instead of the stated `redesign-or-exit-review`.
- **Arithmetic checks out.** Affordability: 20 + 10 + 6 x 4 = 54 and 20 + 10 + 3 x 4 = 42 (recomputed); the per-record control (54) and scope-cut mutant (42) are also consistent. Feasibility 1 + 1 + 1 = 3 slots against 3. Viability: cedar 3 decisions and 2 slots pass, maple scenario 4 slots exceeds 3, revised maple 2 decisions and 2 slots pass. All values are labeled illustrative with "confirm with the user/stakeholder".
- **Rules of thumb are more specific than batch 17's, but two skills still carry transferable pairs.** 24 rules reviewed: 4 transferable, 6 partly, 14 specific. Effectiveness (hidden unresolved work, rehearsal labeling) and Suitability (field preservation, actual intake) each have 2 transferable bullets; these are shared measurement or exchange safeguards that CONTRIBUTING says belong in Workflow or Verification.
- **Promised branches without examples.** Suitability's description trigger "compare task options" and its eval route case ("Choose the report capability that fits this team's stated handoff context") have no option-comparison example. Affordability's Specify and specification pattern include change costs, and its eval route case mentions "support and migration costs", but the ledger sketch and example have no change/migration term.
- **Repeated question-limit text in every Specify step.** As in the rest of the catalogue, each Specify step states "Ask at most three ... questions" and then repeats "ask at most three questions".
- No external standard, URL, clause or unlabeled numeric target appears in the twelve audited files (grep check). The Clarify guard sentence quotes each eval `routing_question` exactly (verified by script). Functionality's guard question omits effectiveness, and Viability's omits sustainability, although both are named in the respective Not-for clauses.

## Structure and description measurements

Measured by script. Line counts include blank lines; body excludes frontmatter. Combined is full SKILL.md plus all its references. These are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 007 affordability | 311 | 124 / 129 | design-guide.md: 32; worked-example.md: 68 | 229 | 4 / 7 / 4 |
| 040 effectiveness | 294 | 124 / 129 | design-guide.md: 32; worked-example.md: 75 | 236 | 4 / 7 / 4 |
| 049 feasibility | 325 | 124 / 129 | design-guide.md: 35; worked-example.md: 77 | 241 | 4 / 8 / 4 |
| 052 functionality | 328 | 120 / 125 | design-guide.md: 37; worked-example.md: 71 | 233 | 4 / 7 / 4 |
| 095 suitability | 331 | 125 / 130 | design-guide.md: 34; worked-example.md: 72 | 236 | 4 / 8 / 4 |
| 112 viability | 345 | 125 / 130 | design-guide.md: 34; worked-example.md: 72 | 236 | 4 / 8 / 5 |

All values are within the contract limits. Every skill has exactly 4 rules; every design guide has a 4-row decision table (Feasibility has 5) and one pseudocode sketch. That shared shape is visible evidence of templating and cannot establish whether counts were content-driven. `python scripts/validate_skills.py --only 7,40,49,52,95,112` (run together with batch 17 ids): 12 checked, 0 errors. `check_descriptions.py` flags are heuristic only.

## Per-skill findings

Transferable means the whole bullet could serve the named sibling unchanged. Partly means the technique transfers but the acceptance framing would need changes. Specific means the sibling has a different acceptance question. These are reviewer judgments under the repository conventions.

### 007 affordability

**Description and boundary:** Triggers and an Ask clause ("spending ceiling, delivery constraints, or continued value?") that matches the routing question; Not-for names feasibility and viability. Use when also routes `efficiency-device-efficiency` for resource use without a monetary constraint, which is a useful extra boundary.

**Repository actions and design depth:** Concrete: batching under a verified provider contract, retention scope, cost admission before priced work, separating fixed and incremental ledger entries. The ledger sketch covers setup + fixed + per-request only; change/migration costs required by the specification pattern are absent. Line 18 of the design guide contains a run of spaces left from a line join (`rates.fixed_period_cost         +`).

**Worked example:** Period, jobs, provider behavior, batch support, artifacts, setup/fixed/charging rule, other items, cap and owner are filled. Before (54 over 50), after (42, same six artifacts), a scope-cut mutant at the same 42 that fails the workload, and a per-record charging control (54 either way). Arithmetic verified. The double-counting rule and the cost-admission design row have no case.

**Three weakest passages:**

- `references/design-guide.md`: "return rates.setup + rates.fixed_period_cost         + workload.priced_request_count * rates.per_request" - No change/migration term although the pattern names "{included_setup_fixed_variable_and_change_costs}".
- `SKILL.md`: "Keep prepaid capacity and incremental spend distinct when comparing options; do not charge the same commitment again as though every request bought it anew." - Not demonstrated anywhere in the example.
- `references/design-guide.md`: "Add an estimate/admission decision before priced work" - Intervention without a sketch or example of the refused/queued result.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Count setup and committed fixed charges within the declared budget boundary; a small per-request price does not establish that the whole workload fits. | viability | Specific | Viability weighs recurring upkeep against value, not a total against a monetary cap. |
| 2. Translate a resource reduction into cost only under the supplied charging rule; fewer calls do not save money in a model that charges only per processed record. | efficiency-device-efficiency | Specific | That sibling accepts resource use per result without any monetary model. |
| 3. Keep prepaid capacity and incremental spend distinct when comparing options; do not charge the same commitment again as though every request bought it anew. | viability | Specific | Ledger attribution of committed versus incremental money is a budget-fit question. |
| 4. Do not declare a cheaper skipped workload affordable for the original scope; identify the removed obligation and obtain a revised budget/scope decision. | feasibility | Partly | Feasibility also refuses to weaken the deliverable; the cost-fit framing is affordability's. |

Transfer counts: 0 transferable; 1 partly; 3 specific.

**Rubric score: 19/20.** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1 (repeated question limit; whitespace artifact in the sketch), 10:2.

### 040 effectiveness

**Description and boundary:** Strong triggers. The Ask clause ("Ask the user if outcomes vs task fit is unclear") omits the capability-presence option that the routing question and Not-for clause include. Use when adds a usability boundary.

**Repository actions and design depth:** Concrete: add a confirmed correction step with readback, carry pending outcomes until downstream evidence arrives, keep unresolved items visible, attribute alternative paths. The completion sketch shows authorization, apply, readback and an unresolved result.

**Worked example:** Goal, eligible tasks, inventory, approved counts, authority, old workflow, outcome boundary, success rule, review state, assistance and owner are filled. Before (maple unresolved while both reviews close), after trace, pending-effect failing case, missing-authority control and alternative-path attribution. The specification pattern requires distinguishing "{achieved_unachieved_and_unobserved_attempts}", but no outcome report with those categories is shown and there is no unobserved case.

**Three weakest passages:**

- `references/worked-example.md`: "Cedar meets its outcome; maple does not." - Correct, but the outcome report the skill asks for (achieved/unachieved/unobserved with a denominator) is never written out.
- Description: "Ask the user if outcomes vs task fit is unclear." - Leaves out functionality, one of the two Not-for siblings.
- `SKILL.md`: "Label outcomes from synthetic or rehearsal traces as rehearsal evidence; only outcomes observed for actual stakeholders show an achieved real-world result." - Generic evidence-labeling safeguard (transferable; see table), and repeated by Report step 5.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Keep stakeholder success separate from feature completion; a reviewed mismatch is not reconciled stock merely because the review screen closes. | functionality | Specific | Functionality accepts the operation's declared effect; effectiveness requires the stakeholder's final state. |
| 2. Allow an agreed alternative path to count when it achieves the same outcome; requiring use of a particular button measures adoption instead of the goal. | suitability | Specific | Suitability evaluates whether the offered capability fits; outcome attainment by any agreed path is effectiveness's question. |
| 3. Reject an outcome shortcut that merely hides unresolved work; deleting a discrepancy from the queue does not establish that its stock was corrected. | suitability | Transferable | Preserving unfinished work in the denominator is a shared measurement safeguard CONTRIBUTING assigns to Workflow/Verification. |
| 4. Label outcomes from synthetic or rehearsal traces as rehearsal evidence; only outcomes observed for actual stakeholders show an achieved real-world result. | viability | Transferable | Viability must equally separate modeled cycles from observed ones; the bullet serves it unchanged. |

Transfer counts: 2 transferable; 0 partly; 2 specific.

**Rubric score: 18/20.** 1:2, 2:2, 3:2, 4:2, 5:1 (two transferable rules), 6:2, 7:2, 8:2, 9:1 (repeated question limit; Rule 4 repeats Report), 10:2.

### 049 feasibility

**Description and boundary:** Triggers and an Ask clause matching the routing question; Not-for names affordability and viability; Use when adds suitability. Clear.

**Repository actions and design depth:** Concrete: probe a permitted local alternative with the real template under the network restriction, convert manual setup into declared prerequisites, reconcile work with capacity, check common availability windows. The gate sketch omits the window reconciliation that the design table's fifth row and the example both use.

**Worked example:** Deliverable, template/data, required output, environment, permitted dependencies, both candidates, output state, capacity, availability, tasks and owners are filled. Before (`ExternalNetworkForbidden`), blocking probe, after composed path with an empty external-call trace and a 3-slot ledger, a placeholder failing alternate, a missing-prerequisite control and a disjoint-window control. No calendar estimate is inferred.

**Three weakest passages:**

- `references/design-guide.md`: "if not candidate.remaining_work_fits_supplied_capacity:" then "return "supported-under-recorded-assumptions"" - No common-window branch; the example's window-birch candidate would be reported as supported by this sketch.
- `references/worked-example.md`: "Complete those declared fixture tasks and reset output to absent." - The three tasks are asserted done with no observable result for "connect writer" beyond the final output line.
- `SKILL.md`: "Aim the probe at the hardest uncertain capability; exercising a placeholder or the easy path leaves the deciding delivery risk untested." - Close to the Verification line "Exercise the potentially blocking required output, not an easier placeholder."

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Keep hard environment constraints in the candidate comparison; a successful remote call is irrelevant when delivery must work with external networking disabled. | suitability | Partly | Suitability's offline receiver rule is analogous; comparing delivery candidates under hard constraints is feasibility's framing. |
| 2. Charge unimplemented integration and prerequisite work to the proposed delivery path even after a spike passes; the probe is evidence, not the finished deliverable. | affordability | Specific | Remaining delivery work as part of achievability is not a monetary-cap question. |
| 3. Check that dependent prerequisites and delivery capacity share a usable window; separately available components and staff do not establish an executable delivery path. | viability | Specific | Viability's ongoing capacity is a renewal question; a shared initial delivery window is feasibility's. |
| 4. Aim the probe at the hardest uncertain capability; exercising a placeholder or the easy path leaves the deciding delivery risk untested. | suitability | Partly | Exercising the hard case is a general verification safeguard; selecting the deciding delivery risk is feasibility's framing. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric score: 18/20.** 1:2, 2:2, 3:1 (gate sketch returns the wrong verdict for the disjoint-window case the skill requires), 4:2, 5:2, 6:2, 7:2, 8:2, 9:1 (repeated question limit), 10:2.

### 052 functionality

**Description and boundary:** Triggers, an Ask clause matching the routing question, and a Not-for clause naming correctness, suitability and effectiveness. The Clarify guard question has no outcome option, so a request about achieved outcomes can only reach effectiveness through the Use-when list.

**Repository actions and design depth:** Concrete: wire an invocable operation, implement the supported state transition and make the consumer honor it, restrict or extend the declared state contract, connect the shipped route. The sequential sketch and its race caveat are accurate.

**Worked example:** Catalogue with actor, input, precondition and result; initial state; authorization scope; unsupported running state; owner. Before (cancel unwired, worker starts the queued job), full after sequence, unsupported-state control and an acknowledge-only placeholder mutant. The "add downloads" trigger and eval route case "the download operation does not exist yet" use a different operation than the example, but the method transfers directly.

**Three weakest passages:**

- `SKILL.md`: "Keep capability presence separate from quality guarantees; an export operation can exist without evidence that it meets a response-time or task-fit objective." - Restates Report step 5 and the design guide's Presence boundary rather than adding an acceptance rule.
- `references/worked-example.md`: "The actor is supplied as authorized by the fixture" - Actor scope is a specification field, but no actor-path case (an operation reachable only by a different actor) is checked.
- `SKILL.md` Clarify: "Is the needed capability absent, incorrectly implemented, or present but unsuitable for this task?" - Omits the effectiveness option named in the Not-for clause.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Define an operation by what the actor can obtain from it, not by a method name; a cancel handler that only acknowledges still lacks the required cancellation effect. | effectiveness | Partly | Effectiveness's pending-effect case is the outcome analogue; operation-level effect is functionality's framing. |
| 2. Keep supported states in the capability claim; queued-job cancellation does not establish cancellation of work already executing. | suitability | Specific | State-scoped capability claims are presence questions, not task fit. |
| 3. Distinguish a catalogue entry from an invocable service path; a disabled button or unwired route does not supply the operation it names. | suitability | Specific | Suitability assumes the capability exists and asks whether it fits. |
| 4. Keep capability presence separate from quality guarantees; an export operation can exist without evidence that it meets a response-time or task-fit objective. | suitability | Partly | A boundary disclaimer shared by the sibling skills rather than a distinct acceptance rule. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric score: 19/20.** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1 (repeated question limit; Rule 4 repeats Report), 10:2.

### 095 suitability

**Description and boundary:** Ask clause matches the routing question; Not-for names functionality and effectiveness; Use when adds interoperability and usability. The trigger "compare task options" promises an option comparison that no reference demonstrates.

**Repository actions and design depth:** Concrete: add a local artifact path, a task-format adapter, explicit zero values, separator refusal. The sketch is exact and consistent with the example.

**Worked example:** Task, source rows, existing capability/output, receiver, format, separator contract, domain, workarounds, receiver state, required rows and owner are filled. Before (`LocalArtifactRequired`), after artifact and receiver output, a zero-dropping mutant and a separator control. The filled-record row "Required local format | header sku|units; ..." contains an unescaped pipe inside a Markdown table cell, which splits the row into an extra cell that renderers such as GitHub drop.

**Three weakest passages:**

- `references/worked-example.md`: "| Required local format | header sku|units; each following line has sku then integer units |" - Unescaped pipe corrupts the rendered filled input.
- Description: "compare task options" - No reference compares two candidate capabilities against one task record.
- `SKILL.md` Done checklist: "Compare task-essential fields, including valid zero values." - The zero-value clause is fixture-specific in a general checklist.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Judge an export by the receiving task's artifact needs, not the existence of a download control; a remote token does not fit a required offline file handoff. | functionality | Specific | Functionality accepts the existing download; task fit to an offline receiver is suitability's question. |
| 2. Keep unaccepted manual re-entry visible as a fit gap; a feature that works only after someone reconstructs its output may not satisfy the stated task. | effectiveness | Specific | Effectiveness may count an agreed alternative path; suitability asks whether the capability itself fits without unaccepted workarounds. |
| 3. Preserve task-essential fields and values during adaptation; a parseable file that drops zero quantities has not fitted the declared inventory handoff. | interoperability | Transferable | Preserving meaning across an exchange is interoperability's acceptance question unchanged. |
| 4. Check fit against the receiving step's actual intake, not its documentation; a documented format can differ from what the recipient's import really accepts. | interoperability | Transferable | Testing the real receiver instead of its documentation applies to an exchange check unchanged. |

Transfer counts: 2 transferable; 0 partly; 2 specific.

**Rubric score: 18/20.** 1:2, 2:2, 3:2, 4:2, 5:1 (two transferable rules), 6:2, 7:2, 8:2, 9:1 (repeated question limit), 10:2.

### 112 viability

**Description and boundary:** Ask clause matches the routing question; Not-for names feasibility, affordability and sustainability, with an explicit note not to substitute business value for an environmental objective. The Clarify guard question omits sustainability.

**Repository actions and design depth:** Concrete: retire an unvalued output while preserving required paths, record adverse scenarios, require owner confirmation, keep value and cost gates separate. The recommendation sketch distinguishes "decision-required" and "redesign-or-exit-review" and does not claim approval authority.

**Worked example:** Offering, horizon, valued outcome, illustrative gates, owner, outputs, authority and decision state are filled. Cedar passes, the maple scenario exceeds capacity, remediation attributes slots, revised maple passes with the decision left pending. The value-failure control is internally inconsistent: "With enabled output unchanged but accepted decisions=[] and upkeep=0" conflicts with the ledger (legacy layout = 2 slots), and empty decisions could be read as `value_evidence_missing`, which the sketch maps to `decision-required`, not the stated result.

**Three weakest passages:**

- `references/worked-example.md`: "With enabled output unchanged but accepted decisions=[] and upkeep=0, the value gate fails even though upkeep is low. Recommendation=redesign-or-exit-review." - Contradicts the ledger and is ambiguous under the sketch's first branch.
- `references/design-guide.md`: "if cycle.value_evidence_missing or cycle.owner_unconfirmed:" - Does not define whether an observed empty decision list is missing evidence or zero outcomes.
- `references/worked-example.md`: "The recurring-work ledger attributes 2 of the scenario's slots to the unused legacy layout" - The attribution is asserted with no source (which tasks, which record).

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do not treat successful initial delivery as evidence of continued stakeholder value; each renewal horizon needs the value evidence its decision rule names. | feasibility | Specific | Feasibility's acceptance ends at delivery; per-horizon value evidence is viability's. |
| 2. Keep low upkeep distinct from worthwhile operation; a cheap service with no required recipient outcome can still fail the chosen continuation gate. | affordability | Specific | Affordability would pass a cheap service; viability requires value. |
| 3. Evaluate remaining obligations under the continuation model rather than using past implementation effort as the sole reason to keep an offering. | feasibility | Specific | Sunk delivery effort versus forward obligations is a continuation question. |
| 4. Keep an ownerless renewal conditional; retained code and a running deployment do not establish that recurring recipient and support obligations will be met. | feasibility | Partly | Feasibility also keeps a candidate conditional on an unresolved prerequisite owner; recurring obligations are viability's framing. |

Transfer counts: 0 transferable; 1 partly; 3 specific.

**Rubric score: 19/20.** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1 (repeated question limit), 10:2. The rubric has no worked-example item; the must-fix example inconsistency is recorded in the fix list instead of being forced into an unrelated item.

## Fix list

1. **All six skills, `SKILL.md` Workflow step 2 (Specify)** - Passage pair, for example in affordability: "Ask at most three grouped questions on the cost boundary, workload/rates, and required behavior before proposing an engineering change." followed by "State every assumption and proposed default to the user before building; ask at most three questions, and stop for the user's reply only when a decision goes beyond the smallest version." Defect: literal repetition; unclear whether the Clarify routing question counts. Severity: should-fix. Fix: merge into one sentence per skill, for example "State every assumption and proposed default before building; ask at most three questions (the Clarify routing question excluded) about {topics}, and stop for the user's reply only when a decision goes beyond the smallest version." The merged text satisfies `equivalent()` in `scripts/add_workflow_guards.py`; run the test suite afterwards.
2. **049 feasibility, `references/design-guide.md` Candidate gate sketch** - "if not candidate.remaining_work_fits_supplied_capacity: return "blocked"" followed by "return "supported-under-recorded-assumptions"". Defect: no common-window check, so the worked example's window-birch candidate (stated as blocked) would be returned as supported. Severity: must-fix. Fix: insert before the final return: "if not candidate.prerequisites_and_capacity_share_window: return "blocked"", and add to the note: "A candidate whose prerequisites and capacity exist only in different windows is blocked for the requested window."
3. **112 viability, `references/worked-example.md` Failing and missing-evidence controls, first paragraph** - "With enabled output unchanged but accepted decisions=[] and upkeep=0, the value gate fails even though upkeep is low. Recommendation=redesign-or-exit-review." Defect: contradicts the ledger (legacy layout = 2 slots) and is ambiguous under the sketch's `value_evidence_missing` branch. Severity: must-fix. Fix: replace with "In the revised maple fixture (only the required local report enabled), the cycle record is present and lists accepted decisions=[], upkeep=1 slot, owner confirmed. The record exists, so this is zero observed outcomes rather than missing evidence; the value gate fails even though upkeep is low. Recommendation=redesign-or-exit-review." In `references/design-guide.md` rename the first condition to "cycle.value_record_absent" and add the note "An observed empty outcome list is zero outcomes, not missing evidence."
4. **040 effectiveness, `SKILL.md` Rules of thumb bullets 3 and 4** - "Reject an outcome shortcut that merely hides unresolved work; ..." and "Label outcomes from synthetic or rehearsal traces as rehearsal evidence; ...". Defect: transferable shared safeguards. Severity: should-fix. Fix: keep their content in Verification ("Retain every eligible attempt", "Do not discard difficult attempts") and Report step 5, and add two outcome-specific rules: "Keep preserved constraints inside the success test; a matching stock count reached by bypassing the approval rule is not an achieved outcome." and "Count each eligible task's outcome once, however many attempts or paths it took; record retries and assistance beside that single result instead of counting them as more successes."
5. **040 effectiveness, `references/worked-example.md`** - No outcome report; the "Evaluation" pattern's "{achieved_unachieved_and_unobserved_attempts}" is never shown. Severity: should-fix. Fix: add after the before section "Outcome report before: eligible=2; achieved=[cedar]; unachieved=[maple]; unobserved=[]." and after remediation "achieved=[cedar,maple]; unachieved=[]; unobserved=[]"; add one case "Task oak: readback unavailable at the boundary -> unobserved, kept in the denominator."
6. **040 effectiveness, description** - "Ask the user if outcomes vs task fit is unclear." Defect: omits the capability-presence option. Severity: should-fix. Fix: "Ask the user: achieved outcome, capability presence, or task fit?" (resulting description: 311 characters, measured). Rebuild the index with `python scripts/build_index.py`.
7. **095 suitability, `SKILL.md` Rules of thumb bullets 3 and 4** - "Preserve task-essential fields and values during adaptation; ..." and "Check fit against the receiving step's actual intake, not its documentation; ...". Defect: transferable to interoperability. Severity: should-fix. Fix: their checks already appear in Verification ("Compare task-essential meaning independently of parse success", "Run the existing receiver"); replace with "Compare candidate capabilities against the same task record when choosing among options; a richer export that needs network retrieval loses to a narrower one the offline receiver accepts." and "Name the receiver and context in every fit claim; the same export can fit one receiving tool and fail another."
8. **095 suitability, description trigger "compare task options" / `references/worked-example.md`** - No option-comparison example, although the eval route case asks to "Choose the report capability that fits this team's stated handoff context". Severity: should-fix. Fix: add a short section "Option comparison" with the same task record: "Option A RemoteArtifact(cedar): receiver returns LocalArtifactRequired, staged_rows=[] -> does not fit. Option B local line adapter: staged_rows equals the source rows -> fits this receiver only." Alternatively narrow the trigger to "check a handoff format".
9. **095 suitability, `references/worked-example.md` line 15** - "| Required local format | header sku|units; each following line has sku then integer units |". Defect: unescaped pipe adds a cell; renderers drop the excess text. Severity: should-fix. Fix: write "header `sku\|units`; each following line has sku then integer units" (escaped pipe).
10. **007 affordability, `references/design-guide.md` Ledger sketch and `references/worked-example.md` filled record** - "return rates.setup + rates.fixed_period_cost         + workload.priced_request_count * rates.per_request". Defect: no change/migration term although the pattern names "{included_setup_fixed_variable_and_change_costs}" and the eval route case says "including support and migration costs"; also a whitespace artifact. Severity: should-fix. Fix: "return rates.setup + rates.fixed_period_cost + rates.change_cost + workload.priced_request_count * rates.per_request" and add a record row "| Change/migration cost | 0 cost units; no migration in this fixture; confirm with the user/stakeholder |".
11. **007 affordability, `references/worked-example.md`** - Rule 3 and failure mode "Double-counting a committed charge as both fixed and incremental spend." have no case. Severity: note. Fix: add a control: "A ledger that also charges the fixed period cost per request totals 20 + 10 + 3 x (4 + 10) = 72; reconciliation removes the duplicated commitment and returns 42."
12. **052 functionality, `SKILL.md` Rules of thumb bullet 4** - "Keep capability presence separate from quality guarantees; ...". Defect: boundary restatement of Report step 5. Severity: note. Fix (optional): "Invoke each operation through the declared actor's own path; an operation reachable only from an operator console is absent for the API caller who needs it."
13. **052 functionality, `SKILL.md` Clarify guard / `evals/052-functionality.json` routing_question** - "Is the needed capability absent, incorrectly implemented, or present but unsuitable for this task?" omits effectiveness, which the Not-for clause names. Severity: note. Fix: if the frozen eval may be changed with user authorization, add "or failing to achieve the outcome"; otherwise leave as is, since Use when covers effectiveness.
14. **112 viability, `SKILL.md` Clarify guard** - The routing question omits sustainability although the Not-for clause names it. Severity: note. Fix: none required for routing between the three business siblings; optionally add to the Clarify step "If the concern is energy, device life or another environmental objective, hand off to `sustainability`."
15. **112 viability, `references/worked-example.md` Remediation proposal** - "The recurring-work ledger attributes 2 of the scenario's slots to the unused legacy layout and 2 to the required local report." Defect: attribution has no listed tasks. Severity: note. Fix: list the slots, for example "legacy layout: template upkeep=1, rendering test=1; local report: data refresh=1, recipient support=1".

Totals: 2 must-fix, 8 should-fix, 5 notes.

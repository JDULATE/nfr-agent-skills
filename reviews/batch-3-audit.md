# Batch 3 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 3 in nfr-list.json (027, 032, 063, 079, 096, 100) and every file under their `references/` directories, plus the matching `evals/NNN-slug.json`. The authoring contract (CONTRIBUTING.md), rubric, disambiguation map and allowlist provide the contract; reviews/batch-9-audit.md was used only as a format model. No other review file was read as evidence. This is an agent review, not an independent human or blinded evaluation. The working tree had uncommitted changes from other work at audit time; findings describe the files as read. No skill, eval, catalogue, index or validator was changed.

- **The Clarify handoff can point to an empty target.** Every Clarify step says "if the answer names a sibling in Use when / Don't use when, hand off to that skill". For 079 the routing-question option "tuning a scalar" (adjustability) is not in that section; for 096 neither option sibling (maintainability, changeability) is there; for 100 "defining the options menu" (configurability) is missing. An agent following the text literally finds no handoff target for those answers. The siblings appear in the description and Definition, so the defect is textual and easy to repair, but it breaks the one step the routing guard depends on.
- **Design guides are field lists, not decision tables with sketches.** The contract asks for "decision tables: observed evidence -> intervention -> how to verify ... and a short code, config, or pseudocode sketch where one applies." Only 027 has a partial decision table; no guide in the batch contains a single code, config or pseudocode block. A resolver (027), template renderer (032), checkpoint record (079) and support collector (096) are all cases where a sketch applies.
- **Worked examples are concrete but uneven on before/after remediation.** 032 (draft selection) and 096 (wrong-context lookup then own job) show a failing state and a fixed state with outputs. 027, 079 and 100 show failing cases but leave the remediation as prose. 063 never states what the repair changed. 027's explicit-false row does not discriminate the bug it claims to test (see 027).
- **Rules of thumb are more specific than in later security batches.** 33 rules: 3 transferable, 15 partly, 15 specific. 079 and 096 are the most distinctive. Transferable items are boundary statements (027 rule 5) or shared obligation ledgers (063 rule 5).
- **A repeated sentence in every Specify step.** Each Specify step says "Ask at most three questions" (or "Ask up to three") and a few lines later "ask at most three questions" again in the shared "State every assumption ..." sentence. This is repetition within one step, separate from the intentional guard sentence, and costs one rubric point on conciseness in every skill.
- **Description Ask clauses are partial.** 079, 096 and 100 put a two-way Ask in the description that drops one of the three routing-question options (see Fix list). 027 and 063 match their routing questions; 032 has no Ask clause.

## Structure and description measurements

Measured with a script over the current working tree. Line counts include blank lines; body excludes frontmatter. Combined = full SKILL.md + all references. Counts are authoring measures, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 027 configurability | 338 | 140 / 145 | design-patterns.md: 51; worked-example.md: 37 | 233 | 6 / 6 / 5 |
| 032 customizability | 301 | 129 / 134 | design-patterns.md: 35; worked-example.md: 33 | 202 | 5 / 6 / 4 |
| 063 maintainability | 346 | 132 / 137 | design-patterns.md: 38; worked-example.md: 41 | 216 | 5 / 7 / 5 |
| 079 reconfigurability | 344 | 141 / 146 | design-patterns.md: 49; worked-example.md: 35 | 230 | 6 / 8 / 4 |
| 096 supportability | 324 | 132 / 137 | design-patterns.md: 37; worked-example.md: 37 | 211 | 6 / 7 / 5 |
| 100 tailorability | 346 | 127 / 132 | design-patterns.md: 36; worked-example.md: 33 | 201 | 5 / 6 / 4 |

All descriptions are within 60-350 characters; all bodies within 80-180 lines; all references under 150 lines. `python scripts/validate_skills.py --only 27,32,63,79,96,100,...` reported 0 errors, and `tests.test_routing_guard` passed. Validation only shows the structure is right, not that the content is good.

Handoff-target check (script: routing-question siblings from each eval's `near_miss[].intended_sibling` compared with backticked slugs in the Use when / Don't use when section):

| Id | Eval siblings | Present in Use when section | Missing |
| --- | --- | --- | --- |
| 027 | adjustability, reconfigurability | both | none |
| 032 | configurability, tailorability | both | none |
| 063 | modifiability, supportability | both | none |
| 079 | adjustability, configurability | configurability | adjustability |
| 096 | changeability, maintainability | neither | changeability, maintainability |
| 100 | configurability, customizability | customizability | configurability |

## Per-skill findings

Transferable = the whole bullet could serve the named sibling unchanged. Partly = the technique transfers but the acceptance framing must change. Specific = the sibling has a different acceptance question. Verdicts use repository conventions, not standard definitions.

### 027 configurability

**Description and boundary:** Options, defaults and precedence versus tuning (adjustability), transition (reconfigurability) and authored behavior (customizability) is clear and matches the disambiguation map. The Ask clause matches the routing question. The guard question fits this skill.

**Repository actions and design depth:** Absence-aware resolver, combination validation, winning-source exposure and consumer readback are concrete code changes. The "missing runtime setting surface" table is the batch's only decision table. No resolver sketch shows how supplied/absent is carried (for example a tagged value or sentinel), so an agent must invent the data shape.

**Worked example:** Defaults, team layer, request overlays and expected results are filled, and rejection rows give failing cases. Two gaps. (1) The row "`review_required=false` | `direct,false`; explicit false is not absence" cannot tell the two behaviors apart: the team layer already supplies `false`, so treating the request's false as absent produces the same `direct,false`. (2) The truthiness-merge remediation is only described ("do not use a truthiness merge"); no before/after resolver output is shown.

**Three weakest passages:**

- `references/worked-example.md`: "`direct,false`; explicit false is not absence" - The expected output is identical whether or not explicit false is distinguished from absence, so the fixture cannot detect the defect it names.
- `SKILL.md`: "If no runtime setting surface exists, then first read `configurability`'s [choice patterns]" - The skill refers to itself in the third person in its own Clarify step; this reads like text moved from another skill and confuses which skill is active.
- `references/design-patterns.md`: "Preserve whether a value was supplied before applying the declared precedence." - States the requirement but gives no representation or sketch for "supplied".

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do distinguish absent, explicit empty, and explicit false values before merging; treating them alike can remove a supported choice while the schema still accepts it. | adjustability | Partly | Applying a tuned value also must not treat false as unset, but the "supported choice" framing is configurability's. |
| 2. Do validate dependent keys as an option combination; silently repairing a conflict makes the displayed choice differ from the supported behavior the user selected. | variability | Partly | Allowed-combination constraints are variability's family-level question; per-instance validation is the local framing. |
| 3. Do bind omitted-key defaults to a declared configuration meaning; an unrelated code fallback changing that meaning silently changes the offered choice space. | adjustability | Specific | Adjustability accepts the effect of a new value, not the declared meaning of absence. |
| 4. Do expose the winning source for an effective option; showing every supplied value without resolution cannot explain which supported choice the consumer used. | tailorability | Partly | Tailorability also records scope and effective precedence of a recipe; source resolution as the acceptance object is local. |
| 5. Do keep built-in option selection separate from user-authored logic; an embedded executable script is not merely another setting when its behavior has no built-in meaning. | customizability | Transferable | The same boundary sentence serves customizability unchanged; it is a routing boundary, not a configurability acceptance check. |
| 6. Don't advertise an ignored compatibility key as effective; retaining its syntax for old documents does not make its requested behavior a currently supported choice. | reconfigurability | Specific | Reconfigurability accepts state handling during transition, not whether a key is an effective option. |

Transfer counts: 1 transferable; 3 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **19/20**. Item 9: repeated "ask at most three questions" in Specify plus the self-referencing Clarify sentence.

### 032 customizability

**Description and boundary:** User-authored templates/rules versus built-in choices and contextual fit is clear. The description says "plugin admission (see extensibility)", while the body's Use when routes "a missing core seam to `extendability`" and never lists `extensibility`. Both are real catalogue slugs, but the description and body point at different siblings for the hook question. No Ask clause in the description, which is acceptable.

**Repository actions and design depth:** Separate artifact storage, explicit public inputs, revision selection and rejection of unsupported tokens are implementable. The guide gives no renderer/validator sketch even though the worked example's grammar would make a short one easy.

**Worked example:** Best in the batch. Public inputs, two artifact revisions, preview versus normal invocation (failing: "new customization is not active"), the fix (selection moved to draft) with outputs, and two rejection cases are filled. It makes no causal claim beyond what the fixture shows.

**Three weakest passages:**

- `SKILL.md` description: "plugin admission (see extensibility)" - Disagrees with the body's `extendability` pointer and the Use when section omits `extensibility`, so the hook boundary has two names.
- `references/design-patterns.md`: "Define which revision each invocation uses and how invalid edits affect prior selection." - The invalid-edit-with-prior-selection behavior is never shown in the example (an invalid save while `approved` stays selected).
- `SKILL.md`: "Limits: host changes disclosed separately; no claim of arbitrary code execution support." - Good limit, but no Verify or Done item checks that the artifact cannot execute code; it relies on the reader.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do prove a result derives from stakeholder-authored content; adding a developer preset with a customer label cannot establish user-defined behavior. | tailorability | Specific | Tailorability accepts fit from supported presets; authored-content derivation is customizability's question. |
| 2. Do supply author-visible inputs explicitly; a custom result requiring private host fields demonstrates a missing authoring capability, not a successful customization. | extensibility | Partly | Extension contracts also limit access to public APIs; the "authoring capability" framing is local. |
| 3. Do separate host admission changes from the authored artifact; a per-customer source fork can conceal that stakeholders still cannot introduce their own behavior. | extendability | Partly | Core-change scope is extendability's measure; "stakeholders still cannot introduce" is the local acceptance. |
| 4. Do trace save, selection, and invocation to the same artifact revision; previewing an edited draft while normal execution uses a built-in leaves the customization unproved. | configurability | Partly | Saved-versus-applied revision is also a configurability verification point; preview-versus-normal path is local. |
| 5. Don't silently drop unsupported authored expressions to obtain a plausible result; a partly ignored artifact cannot be accepted as the stakeholder's intended behavior. | configurability | Partly | Mirrors "silently accepted unknown keys"; the object (authored expression) differs. |

Transfer counts: 0 transferable; 4 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **19/20**. Item 9: repeated three-question limit.

### 063 maintainability

**Description and boundary:** Recurring upkeep versus one edit (modifiability) and a support encounter (supportability) is clear; the Ask clause matches the routing question. The description names evolvability, but the Use when section does not; evolvability is only in Definition.

**Repository actions and design depth:** Retained repair fixtures, regeneration from source, operator-step ledger and clean-checkout rehearsal are concrete repository work. Effort accounting is honest (active versus waits, forecasts labeled). No sketch of a ledger entry or fixture layout.

**Worked example:** The stale-cache diagnosis is supported by the fixture (cached `ready`, canonical `pending`). The arithmetic is correct (12 + 18 + 9 = 39, independently recomputed). But the repair is never specified: "Corrected source/procedure" names no changed rule, invalidation or code path, so the "after" state is an asserted result without the remediation itself. The relationship between "lookup artifacts" regenerated from the rule source and the "cache" that went stale is also left unclear.

**Three weakest passages:**

- `references/worked-example.md`: "Corrected source/procedure plus passing `lookup-stale`, not just hand-edited output" - The actual correction is unfilled, so a reader cannot check the before/after remediation the contract requires.
- `references/worked-example.md`: "regenerates its lookup artifacts from a declared rule source" - It is not stated whether the stale cache is one of those generated artifacts, so the regeneration step's link to the defect is unclear.
- `SKILL.md`: "Example bound: 30 minutes active work per task" - Properly labeled illustrative, but no Done item requires recording who performed the task (author versus declared maintainer), which is what the expert-only rule depends on.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do replay later upkeep against retained repair fixtures; a patch that makes the next maintainer rediscover a solved defect shifts rather than reduces lifecycle work. | modifiability | Partly | Regression replay also bounds one change's impact; "next maintainer rediscover" is lifecycle framing. |
| 2. Do retain the regeneration path, not only repaired generated output; a hand-edited artifact that breaks again on regeneration creates recurring maintenance debt. | modifiability | Partly | Editing source not output also matters for one change; recurring debt is the local acceptance. |
| 3. Do make diagnosis prerequisites available in the declared maintainer context; success by an expert's private remembered steps cannot establish a reusable upkeep path. | supportability | Partly | The support path must also be followable without admin-only steps; the actor (maintainer versus support provider) differs. |
| 4. Do charge recurring operator repair steps to upkeep after a code simplification; moving the work into an undocumented manual ritual does not make maintenance cheaper. | modifiability | Specific | One-change impact does not account for continuing operator cost. |
| 5. Don't accept temporary repair scaffolding as free after closing its defect; keep its owner, repeated checks, and removal condition in the continuing upkeep ledger. | evolvability | Transferable | Inherited obligations with owner and exit condition across successive changes are exactly evolvability's ledger. |

Transfer counts: 1 transferable; 3 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**. Item 5: only one fully specific rule. Item 9: repeated three-question limit.

### 079 reconfigurability

**Description and boundary:** State across transitions versus options menu and scalar tuning is clear and matches the map. The description Ask ("whether the arrangement changes or a value is tuned") omits the options-menu branch of the routing question. In the body, `adjustability` is handled in Clarify and Design text but is missing from the Use when section that the guard hands off from.

**Repository actions and design depth:** Admission boundary, per-task arrangement identity, partial-application checkpoint and state-compatible reversal are concrete and well reasoned. "Delaying a target owner" is a good, executable verification idea. No sketch of the checkpoint/ownership record.

**Worked example:** Strong carried state (amber/violet/slate across arrangements and steps), an injected counterexample (A deletes violet before B records), and a failing reversal (A cannot read `validate`). The remediation for the deletion counterexample is only implicit (the acknowledged-transfer row); there is no explicit before/after showing the corrected order and its reconciled identities.

**Three weakest passages:**

- `SKILL.md` Use when / Don't use when: lists only `configurability` and `evolvability` - The guard's "tuning a scalar" answer names `adjustability`, which this section lacks, so the handoff condition cannot fire as written.
- `references/worked-example.md`: "Inject a counterexample where A deletes violet before B records ownership." - Failing case without the paired remediated trace (A retains violet until B's acknowledgement) and its reconciliation output.
- `references/worked-example.md`: "Rehearse forward completion under B or an explicitly approved conversion" - Leaves the reversal branch with no worked outcome; acceptable as a limit but the example ends on an unfilled choice.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do attach work to its arrangement identity during cutover; a target-ready signal cannot explain which semantics an old in-progress task will finish under. | configurability | Specific | Option validity has no in-progress task semantics. |
| 2. Do define who accepts new work while old ownership drains or transfers; changing routing first can strand accepted tasks between otherwise valid arrangements. | adjustability | Specific | Scalar tuning within one arrangement has no ownership drain. |
| 3. Do checkpoint actual accepted ownership, not just a saved target configuration; resuming from a file revision alone can skip work never admitted by the new owner. | configurability | Specific | Saved-versus-accepted ownership is a transition question only. |
| 4. Do test reversal against state written after partial application; restoring the old selector cannot make that state readable under old arrangement semantics. | evolvability | Partly | Successive migrations also face backward-compatibility of written state; partial-application framing is local. |
| 5. Do finish representative work through the target after cutover; validating its document or starting an empty target does not prove the running arrangement changed. | configurability | Partly | Mirrors "accepted-but-unused choice"; the running-arrangement change is local. |
| 6. Don't hide mixed old/target ownership behind a single applied flag; partial application needs a recoverable owner for each retained task before completion. | adjustability | Specific | No mixed ownership exists for a scalar tune. |

Transfer counts: 0 transferable; 2 partly; 4 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**. Item 3: guard handoff target `adjustability` absent from Use when. Item 9: repeated three-question limit.

### 096 supportability

**Description and boundary:** Support encounter versus upkeep, observability and delivery handoff matches the map. But the Use when section names only `debuggability` and `observability`; the two siblings named by the routing question (maintainability, changeability) are absent, so the guard's handoff instruction has no target for either alternative answer. The description Ask ("support investigation or implementation upkeep?") drops the changeability branch.

**Repository actions and design depth:** Case-bound collector, reason-to-action mapping, precondition-checked remedy, synthetic forbidden markers and escalation record are concrete code/runbook/test changes. How the `reason` field is derived by diagnostic code is not sketched.

**Worked example:** Filled bundle JSON, permitted/excluded fields, a forbidden-marker check, a failing lookup and a successful journey (`report-cedar`). One unsupported step: the fixture never establishes that `job-moss` is the job the user meant. The user requested `job-lilac`, and the remediation "User selects their own `job-moss`" assumes the intended id without a fixture fact.

**Three weakest passages:**

- `SKILL.md` Use when / Don't use when: routes only to `debuggability` and `observability` - Neither guard alternative (maintainability, changeability) is listed, so "hand off to that skill" is unexecutable as written.
- `references/worked-example.md`: "User selects their own `job-moss`, same context" - Treats moss as the intended report without a fixture fact (for example, the user confirms a mistyped id). That attributes the fix to a cause the fixture does not show.
- `references/worked-example.md`: "reason `context_mismatch`" (bundle field) - The diagnostic code that produces this reason is the central repository change, yet no mapping or sketch shows how it is computed without exposing the foreign job.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do bind a diagnostic bundle to the reported case's revision and actor context; explaining a current build under admin access can misresolve an older customer symptom. | debuggability | Partly | Localizing a failure also needs the right revision; actor-context binding for a support case is local. |
| 2. Do collect fields that distinguish a runbook decision; a larger bundle with no action-bearing difference increases collection without making that case resolvable. | observability | Partly | Telemetry should answer questions too; tying it to a runbook decision is local. |
| 3. Do test each remedy's case preconditions; a generic retry or reset can hide the symptom while leaving the reported user's underlying outcome unresolved. | maintainability | Specific | Upkeep does not accept per-case remedy applicability. |
| 4. Do verify resolution through the affected actor's journey; an operator-only success cannot close a case whose user still cannot complete the task. | observability | Specific | Observability accepts state inference, not user-journey resolution. |
| 5. Do retain the minimum missing evidence and authority in an escalation proposal; forwarding an unexplained log dump does not establish a usable next support action. | changeability | Specific | A change handoff accepts approval/adoption progress, not a support escalation record. |
| 6. Don't label a new log statement a support improvement until the case decision and permitted action can be followed from it by the declared support provider. | observability | Partly | Mirror of observability's "a log is not an answer" check, framed for the support provider. |

Transfer counts: 0 transferable; 3 partly; 3 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**. Item 3: guard handoff targets missing. Item 9: repeated three-question limit.

### 100 tailorability

**Description and boundary:** Fitting supported behavior to a named context versus authored behavior and the options menu matches the map. Triggers are tied to the worked example ("choose night-shift presets"); "fit team schedules" points at scheduling, which the skill never covers. The Use when section lacks `configurability` although the routing question names "defining the options menu".

**Repository actions and design depth:** Need-to-choice matrix, scoped recipe, unaffected-context control and gap record are concrete docs/config/test work. Scope-selector mechanics are left to the project, which is reasonable, but no config sketch of a scoped override is given.

**Worked example:** Supported choices, needs, actor, initial state, approve/release outputs and the day-context control are filled. The failing case ("A global reviewed default that unexpectedly changes the day context fails") is prose only; there is no row pair showing the failing global-default output and the scoped-override output.

**Three weakest passages:**

- `SKILL.md` description: "fit team schedules" - A trigger for scheduling, which no workflow step, pattern or example covers; it widens routing beyond demonstrated scope.
- `references/worked-example.md`: "A global reviewed default that unexpectedly changes the day context fails the declared preservation check" - Failing case stated in prose without fixture outputs or the before/after remediation.
- `references/worked-example.md`: "Existing reviewed-route commit" - "Commit" is undefined in the fixture; the mechanism that writes `manifest-umber` is asserted, not specified.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do link each selected option to a named context need and task result; a long preset list cannot demonstrate that this stakeholder's operating constraints fit. | configurability | Specific | Configurability accepts option validity, not a stakeholder's task fit. |
| 2. Do retain unmet must-haves as fit gaps; relabeling them preferences makes an unsupported context appear accommodated without changing the available behavior. | adaptability | Partly | Honest gap retention transfers to any accommodation claim; must-have versus preference for a context is local. |
| 3. Do keep a reproducible recipe of supported choices; an undocumented source patch turns contextual fitting into new behavior without exposing that scope change. | customizability | Partly | Mirror of customizability's "per-customer source fork" boundary. |
| 4. Do test shared outcomes as well as local preferences; a team-friendly route that omits a required common commit is not an acceptable fit under that shared obligation. | customizability | Specific | Authored behavior acceptance does not require shared cross-context outcomes. |
| 5. Don't change a global default merely to fit one team unless its wider effects are accepted; local fit is unproved if other declared contexts silently lose theirs. | configurability | Partly | Default scope is a configurability concern; per-context fit is the local framing. |

Transfer counts: 0 transferable; 3 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:1, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**. Item 3: guard handoff target `configurability` missing. Item 9: repeated three-question limit.

## Cross-skill counts, evidence and limitations

- All 33 rules reviewed: 3 transferable, 15 partly, 15 specific. These are editorial judgments, not model evaluations.
- Every workflow step in all six skills has an If/then decision; every Clarify step reads the code and docs before specifying.
- Every illustrative number (0 unknown keys, 1 artifact, 3 tasks / 30 minutes, 0 lost identities, 1 case bundle, 0 unmet must-haves) is labeled and paired with "confirm with the user/stakeholder". No external standard is cited in these six skills; none is permitted for 27, 32, 79, 96 or 100, and ISO/IEC 25010 (permitted for 63) is not used. No invented tool, flag or statistic was found.
- No runtime, fixture or reader test was executed; worked examples remain hypothetical, as each states.

## Fix list

1. **079 reconfigurability, `SKILL.md`, Use when / Don't use when** - Defect: the guard's "tuning a scalar within the same setup" answer names `adjustability`, which is absent from this section, so the handoff cannot fire. Severity: must-fix. Fix: add the bullet "- Route tuning a scalar within the unchanged arrangement to `adjustability`; a value readback does not need a transition contract."
2. **096 supportability, `SKILL.md`, Use when / Don't use when** - Defect: neither guard alternative (`maintainability`, `changeability`) is listed. Severity: must-fix. Fix: add "- Route recurring code upkeep to `maintainability` and a pending change approval or adoption handoff to `changeability`; neither is a support encounter."
3. **100 tailorability, `SKILL.md`, Use when / Don't use when** - Defect: "defining the options menu" (configurability) is missing as a handoff target. Severity: must-fix. Fix: add "- Route defining the available settings and their validity to `configurability`; fitting assumes those choices already exist."
4. **027 configurability, `references/worked-example.md`, row "`review_required=false` | `direct,false`; explicit false is not absence"** - Defect: the result is the same whether or not explicit false is treated as absence (the team layer is already false), so the row cannot detect the defect. Severity: must-fix. Fix: add a second fixture with team `{"route":"guided"}` (review inherited `true` from defaults) and the request `review_required=false`. Expected: "Reject `guided,false`; a truthiness merge would silently yield `guided,true`."
5. **027 configurability, `references/worked-example.md`** - Defect: no before/after remediation output. Severity: should-fix. Fix: add two lines: "Before (truthiness merge): request `review_required=false` over team-absent -> `guided,true` (wrong source: defaults). After (supplied-aware merge): -> reject `guided,false` with key `review_required` and source `request`."
6. **027 configurability, `SKILL.md` Clarify, "first read `configurability`'s [choice patterns]"** - Defect: self-reference in the third person reads like text moved from a sibling. Severity: note. Fix: replace with "first read the [choice patterns](./references/design-patterns.md)".
7. **063 maintainability, `references/worked-example.md`, "Corrected source/procedure plus passing `lookup-stale`"** - Defect: the repair itself is unfilled, so the before/after remediation cannot be checked. Severity: should-fix. Fix: name the concrete fixture correction, for example "Before: cache entry written only at regeneration; after: canonical-state write invalidates the `parcel-lilac` cache entry (fixture rule)". Also say whether the cache is a generated lookup artifact.
8. **096 supportability, `references/worked-example.md`, "User selects their own `job-moss`, same context"** - Defect: the fixture does not say moss was the intended job, so the fix rests on an assumed cause. Severity: should-fix. Fix: add the fixture fact "The user confirms `job-lilac` was a mistyped id for `job-moss`", or change the row to "If the user confirms `job-moss` is intended ...".
9. **096 supportability, `references/design-patterns.md`, "Case-bound diagnostic artifact"** - Defect: no sketch of how the collector derives `reason` without reading the foreign job's content. Severity: should-fix. Fix: add a 4-6 line pseudocode block: look up the job's owning context only; if it differs from the requested context, emit `context_mismatch` with no job fields; if pending, emit `pending`; otherwise emit `unknown`.
10. **100 tailorability, `references/worked-example.md`, "A global reviewed default ... fails"** - Defect: the failing case has no outputs and no before/after. Severity: should-fix. Fix: add two table rows. "Before: global `workflow=reviewed` -> fresh day task `awaiting-review` (fails day baseline)." "After: night-scoped `workflow=reviewed`, day keeps `direct` -> day task released with manifest."
11. **100 tailorability, `SKILL.md` description, "fit team schedules"** - Defect: the trigger is outside the demonstrated scope. Severity: should-fix. Fix: replace with "fit our team's workflow with existing options". Rebuild the index afterwards.
12. **079 reconfigurability, `references/worked-example.md`, "Inject a counterexample where A deletes violet before B records ownership."** - Defect: failing case without a paired remediated trace. Severity: should-fix. Fix: add "Remediation: A marks violet `transferring` and deletes it only after B's acknowledgement; reconciliation shows violet owned by exactly one of A/B at every checkpoint."
13. **032 customizability, `SKILL.md` description, "plugin admission (see extensibility)"** - Defect: disagrees with the body's `extendability` pointer, and the Use when section omits `extensibility`. Severity: should-fix. Fix: add to Use when "- Route admitting a plugin through an existing extension contract to `extensibility`; keep `extendability` for building a missing core seam."
14. **032 customizability, `references/worked-example.md`** - Defect: the invalid-edit-with-prior-selection behavior promised by the design guide is not shown. Severity: note. Fix: add the row "Save invalid draft `[[parcel` while `approved` selected | Save rejected or draft marked invalid; normal invocation still `Delivery parcel-green`; author sees the invalid-result evidence."
15. **079, 096, 100 descriptions, Ask clauses** - Defect: two-way Ask clauses drop one routing-question option (079 drops the options menu, 096 drops the delivery handoff, 100 drops the options menu), so the description and body disagree. Severity: should-fix. Fix: either delete the Ask clause, since the body guard already asks, or rewrite it as the full three-way question within the 350-character limit. Rebuild the index afterwards.
16. **All six skills, `SKILL.md` Specify step, second "ask at most three questions"** - Defect: the limit is stated twice in the same step. Severity: should-fix. Fix: shorten the shared sentence to "State every assumption and proposed default to the user before building; stop for the user's reply only when a decision goes beyond the smallest version."
17. **027, 032, 079, 096 `references/design-patterns.md`** - Defect: no code, config or pseudocode sketch where one applies, and bullet lists instead of the contract's decision table. Severity: should-fix. Fix: convert each guide to a table with the columns observed evidence | intervention | trade-off | how to verify, and add one short sketch per guide: a supplied-aware resolver (027), a token renderer with reject-on-unknown (032), a per-task checkpoint record `{id, arrangement, owner, step, ack}` (079), and the reason collector (096, item 9). Keep each guide at 80 lines or fewer.
18. **063 maintainability, `SKILL.md` Use when / Don't use when** - Defect: the description names `evolvability`, but the Use when section does not. Severity: note. Fix: add "- Route an ordered sequence of future migrations to `evolvability`."

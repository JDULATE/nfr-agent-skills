# Batch 17 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 17 in nfr-list.json (053 generality, 085 reusability, 107 uniformity, 109 variability, 111 versatility, 114 wrappability), every file under each skill's `references/`, and the matching `evals/NNN-slug.json`. CONTRIBUTING.md, the quality rubric, the disambiguation map and the standards allowlist supply the contract; `reviews/batch-9-audit.md` was used only as a format model. No other review file was read as evidence. This is an agent review, not an independent human or blinded evaluation. The audit reads the working tree as it stood at audit time; no skill, catalogue, index, validator or threshold was changed.

- **Worked examples are the strongest part of the batch.** All six fill their inputs, carry state between steps, show a failing "before" case, a remediation with literal after-values, and at least one mutant/negative control. The 16-row Variability selection table was recomputed by script against its two constraints: 16 rows, 0 mismatches, 9 valid. No unsupported causal claim was found; each example has an explicit Limits section.
- **Sketches are slightly behind their examples.** Uniformity's alias parser has no result when neither field is supplied, Generality's evaluator does not show the rule validation that the example says returns `UnsupportedFamily`, and Versatility's dispatch sketch has no role context object although the Design step and the failing control both depend on one. None of these is wrong, but an agent copying the sketch would omit the behavior the example checks.
- **Rules of thumb still contain transferable bullets.** 24 rules reviewed: 5 transferable, 14 partly, 5 specific. Wrappability has 2 transferable rules (duplicated business logic and unsafe replay); Reusability, Uniformity and Variability have one each. CONTRIBUTING requires moving or deleting transferable bullets. Because every skill has exactly 4 rules, deleting them without replacement would breach the 4-6 range, so the fix list proposes specific replacements.
- **Repeated question-limit text in every Specify step.** Each Specify step says "Ask at most three questions about ..." and then the repo-wide guard text says again "ask at most three questions". The duplication is literal repetition (rubric item 9), and it leaves unclear whether the Clarify sibling-boundary question counts toward the three.
- **Description Ask clauses are uneven.** Reusability's Ask clause matches its routing question; Variability's lists "custom content" as the third option while its Not-for clause and routing question name reconfigurability (live switching); Generality's Ask clause is a within-skill specification question rather than the sibling choice; Uniformity has none. The Clarify guard sentence in every skill quotes its eval `routing_question` exactly (verified by script), and in each case the options map to siblings named in Use when / Don't use when.
- **Uniformity's boundary differs from the disambiguation map.** Map row 107 contrasts uniformity with `simplicity`; the skill and its eval contrast it with `standardizability-standardization-standard` and `consistency`, and never mention simplicity.

## Structure and description measurements

Measured by script. Line counts include blank lines; body excludes frontmatter. Combined is full SKILL.md plus all its references. These are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 053 generality | 331 | 122 / 127 | design-guide.md: 34; worked-example.md: 71 | 232 | 4 / 7 / 4 |
| 085 reusability | 331 | 124 / 129 | design-guide.md: 37; worked-example.md: 73 | 239 | 4 / 8 / 4 |
| 107 uniformity | 339 | 122 / 127 | design-guide.md: 33; worked-example.md: 66 | 226 | 4 / 7 / 4 |
| 109 variability | 341 | 123 / 128 | design-guide.md: 36; worked-example.md: 80 | 244 | 4 / 8 / 4 |
| 111 versatility | 319 | 120 / 125 | design-guide.md: 34; worked-example.md: 74 | 233 | 4 / 7 / 4 |
| 114 wrappability | 325 | 124 / 129 | design-guide.md: 42; worked-example.md: 69 | 240 | 4 / 8 / 5 |

All descriptions are within 60-350 characters, bodies within 80-180 lines, references under 150 lines and design guides under 80. Every skill has exactly 4 rules, 7-8 done checks and 4-5 failure modes, and every design guide has a 4-row decision table plus one pseudocode sketch. That uniform shape is visible evidence of templating; it cannot by itself show whether the counts were content-driven. `python scripts/validate_skills.py --only 53,85,107,109,111,114` (run together with batch 18 ids): 12 checked, 0 errors. `check_descriptions.py` reports heuristic flags only (for example `UNRESOLVED 107-uniformity:should_trigger[2]: no_keyword_signal; Make these APIs consistent.`), which are not routing accuracy.

## Per-skill findings

Transferable means the whole bullet could serve the named sibling unchanged. Partly means the technique transfers but the acceptance framing would need changes. Specific means the sibling has a different acceptance question. These are reviewer judgments under the repository conventions.

### 053 generality

**Description and boundary:** What/when, three natural triggers and a Not-for clause naming versatility and reusability. The Ask clause ("Ask the user which case family and common rule are intended if unstated") asks a specification question, not the sibling choice; the boundary is carried only by the Not-for clause. The Clarify guard question matches the eval and names both siblings correctly. The `expressiveness` route in Use when is a useful extra boundary.

**Repository actions and design depth:** Concrete: replace a field-name switch with a rule object (field, bounds, inclusion flags), validate family assumptions, refuse outside-family members, and inspect callers for displaced dispatch. The decision table gives four observed-evidence rows with verification. The sketch omits rule validation and missing-field handling that the reference prose and example rely on.

**Worked example:** Family, operation, dimensions, invariants, fields, exclusions, state and owner are filled. Before case (`duration/(10,20]` returns `UnsupportedField`) is a real failure inside the declared family; the after table checks both bounds and equality semantics on two fields. Caller-branch mutant and categorical outside-family control are present. The caller negative is narrative only, with no stated inspection method. No unsupported causal claim.

**Three weakest passages:**

- `SKILL.md`: "Make legitimate variation visible in the model." - Not objectively checkable; "visible" and "legitimate" have no test.
- `references/design-guide.md`: "value = record[rule.field]" / "if not finite_numeric(value):" - The sketch validates only the record value; the invariant "lower is below upper", bound types and missing fields (listed as exclusions) are not represented, while the example says "Model validation returns UnsupportedFamily before comparison".
- `references/worked-example.md`: "A mutant generic core handles both fields, but its caller chooses an entirely separate duration evaluator by field name." - States the failure but not what source inspection searches for, so the check is not reproducible.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Represent a family's varying field as data when its operation is unchanged; a growing switch on member names preserves special cases rather than generality. | reusability | Specific | Reuse is accepted by one artifact serving a new consumer, not by removing member-name dispatch inside a family. |
| 2. Keep invariant operation meanings stable across members; inclusive bounds must not silently become exclusive merely because the field name changes. | uniformity | Partly | Stable meaning across like elements is also a peer-convention concern; here it is one abstraction's invariant across family members. |
| 3. Exclude cases that lack the common operation's assumptions; treating unordered values as ordered intervals does not broaden a valid interval abstraction. | uniformity | Partly | Uniformity likewise keeps semantically different look-alikes out of the peer set; the family-assumption framing is specific here. |
| 4. Check callers for case-specific reconstruction of the supposed common model; moving member branches outside the abstraction does not remove redesign. | reusability | Partly | Inspecting consumers for copied logic transfers; the acceptance object (no per-member redesign) is generality's. |

Transfer counts: 0 transferable; 3 partly; 1 specific.

**Rubric score: 19/20.** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1 (Specify repeats "ask at most three questions"), 10:2.

### 085 reusability

**Description and boundary:** Triggers are natural; the Ask clause ("same code, broader input model, or joined stages?") matches the routing question and the Not-for clause names generality and composability. Use when also routes versatility. Clear.

**Repository actions and design depth:** Concrete and code-level: change the signature to take explicit rows, move decoding and presentation into consumer adapters, replace a CLI copy with an invocation, keep authority checks at each boundary, keep an adaptation ledger. Sketch shows `check_rows`, `web_check`, `cli_check`. Strong.

**Worked example:** Artifact revisions (amber/birch), contexts, inputs, expected findings, both envelopes, ambient dependency, allowed edits and owner are filled. Before (`MissingWebContext`), remediation ledger, after outputs for both consumers, valid-row case and two failing controls (copied checker, reintroduced ambient read) are concrete. Gaps: the CLI no-finding output "ok" appears only in the after section and is not in the filled record; the authority branch (Rule 4, design row 4, a Verification line) is never exercised; how "Both traces identify import/check_rows revision birch" is obtained is not stated.

**Three weakest passages:**

- `references/worked-example.md`: "shared findings=[]; web output={findings:[]}; CLI output=ok." - "ok" is a new output value not declared in the filled record.
- `references/worked-example.md`: "Policy scope | existing authorized preview/preflight callers supplied by fixture" - The authority-inheritance rule and "Check that reuse does not grant the new caller unrelated original-context privileges" have no fixture case.
- `SKILL.md`: "Ask at most three questions about consumer needs, context policy, and allowed shared/adapter edits before extracting dependencies." followed by "ask at most three questions" - Repeated limit in one step.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Replace ambient context reads with the artifact's actual input needs; passing a whole web request into the CLI merely recreates the original dependency. | wrappability | Specific | A wrapper keeps the native implementation as-is; removing ambient dependencies from the shared artifact is reuse-specific. |
| 2. Keep input decoding and output presentation in consumer-owned adapters so the shared artifact does not accumulate every entrypoint's conventions. | wrappability | Partly | Adapters translating I/O also define wrapping; the "shared artifact does not accumulate conventions" acceptance is reuse framing. |
| 3. Treat copied checker logic as a fork, not shared reuse; identify the executable artifact each consumer really invokes. | wrappability | Transferable | Wrappability Rule 2 already says to invoke the retained operation rather than duplicating its logic; the bullet serves it unchanged. |
| 4. Declare the authority the shared artifact needs as an explicit input; inheriting the original context's session or credentials makes every new consumer depend on it invisibly. | versatility | Partly | Versatility also forbids inheriting a carried write capability; here the concern is a cross-context dependency rather than a role switch. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric score: 18/20.** 1:2, 2:2, 3:2, 4:2, 5:1 (one transferable rule), 6:2, 7:2, 8:2, 9:1 (repeated question limit), 10:2.

### 107 uniformity

**Description and boundary:** Triggers are realistic API tickets. Not-for names standardizability-standardization-standard and consistency; no Ask clause, which is acceptable because the Not-for states the ambiguity. The disambiguation map row 107 instead contrasts `simplicity`, which the skill never mentions. The description and example cover only list-route paging, while the eval route case "Align the peer forms' treatment of the same validation action" expects forms to route here.

**Repository actions and design depth:** Concrete: map handlers to a canonical field, change actual input paths, add a shared conflict rule, retain semantic exceptions. The sketch implements alias conflict refusal. It returns nothing when neither field is present, although the before state uses a `MissingLimit` result.

**Worked example:** Peers, operation, convention, alias, conflict rule, item lists, state, excluded byte operation and owner are filled. Before (orders `MissingLimit`), after table with canonical, alias, agreeing and conflicting inputs, failing handler control (fixed count 1) and a byte-budget exception with literal values. The before state for list-products with `{pageSize:2}` is not stated.

**Three weakest passages:**

- `references/design-guide.md`: "return canonical if canonical exists else alias" - Undefined result when both are absent; the next lines say "Do not invent a default" but give no refusal.
- `SKILL.md`: "Keep aligned peer conventions separate from agreement between values; matching field names do not show that peers return the same state (see `consistency`)." - Restates the Definition boundary and the Verification line "Do not infer value consistency"; it is a routing note rather than a rule.
- `references/worked-example.md`: "Input {page_limit:2} yields products=[pen,book]." - Only one before input per peer; whether products accepted the legacy alias before the change is not filled.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Group peers by equivalent operation before aligning their surface; a byte budget and an item count must not acquire the same meaning merely by sharing a name. | standardizability-standardization-standard | Specific | Choosing a convention does not decide which existing peers are comparable; peer-set membership is uniformity's question. |
| 2. Apply the canonical convention to actual handlers as well as examples; documentation-only alignment leaves callers facing different peer contracts. | conformance | Transferable | Checking the shipped artifact rather than its documentation is exactly a conformance check against a supplied rule. |
| 3. Keep compatibility aliases subordinate to one declared canonical surface; conflicting alias values need an explicit resolution or refusal on every peer. | standardizability-standardization-standard | Partly | Alias policy is part of a published convention; requiring the same resolution on every peer is the uniformity framing. |
| 4. Keep aligned peer conventions separate from agreement between values; matching field names do not show that peers return the same state (see `consistency`). | consistency | Partly | It is a scope boundary shared with the sibling's Definition rather than a distinct acceptance rule. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric score: 18/20.** 1:2, 2:2, 3:2, 4:2, 5:1 (one transferable, one boundary-restatement rule), 6:2, 7:2, 8:2, 9:1 (repeated question limit; Rule 4 repeats Definition/Verification), 10:2.

### 109 variability

**Description and boundary:** Triggers are good. The Ask clause ("feature-combination rules, instance settings, or custom content?") does not match the routing question ("product-family combination control, a supported instance setting, or switching an operating configuration?"), and its third option points toward customizability while the Not-for clause names reconfigurability. Body boundaries (binding stage, build-time versus live) are clear.

**Repository actions and design depth:** Concrete build-logic changes: encode implications/exclusions, validate the full selection before emitting artifacts, map features to emitted modules, keep the binding stage explicit. The sketch is runnable-shaped and consistent with the example.

**Worked example:** Variation points, defaults (none), binding stage, two constraints, derivation, initial artifacts, refusal order and owner are filled. The full 16-row validity table is correct (script recomputation: 0 mismatches, 9 valid). Before failure, after derivation traces for valid and invalid selections with empty artifact state, a direction control and a dropped-feature mutant. The Limits section honestly says the table is not execution evidence for all builds.

**Three weakest passages:**

- Description: "For editions, Ask the user: feature-combination rules, instance settings, or custom content?" - Options disagree with the guard question and the Not-for clause.
- `SKILL.md` Verification: "Preserve implication direction: export requiring audit does not force export into every audited variant." - Near-verbatim repeat of Rule 4.
- `references/worked-example.md`: "Refusal order | sync/store check, then export/audit check" - Declared but never exercised: no double-violation selection (for example local/sync/export without audit) shows which refusal is returned.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Validate the selected family member before deriving artifacts; rejecting a manifest after emitting incompatible modules does not prevent an invalid variant. | configurability | Partly | Validating settings before applying them transfers; pre-derivation of family artifacts is variability-specific. |
| 2. Keep the binding stage explicit; a build-time feature choice does not establish a supported setting or safe transition in an already running instance. | configurability | Specific | The binding stage is the criterion that separates family variation from instance settings. |
| 3. Make every enabled feature visible in derivation evidence; silently dropping a selected feature changes the variant instead of satisfying its constraints. | configurability | Partly | A silently ignored setting is the analogous instance failure; derivation evidence is the variability framing. |
| 4. Encode each feature constraint with its direction; "export requires audit" still permits audit without export, unlike a mutual dependency. | configurability | Transferable | Validated setting combinations (the sibling's eval case) need the same one-way implication handling unchanged. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric score: 17/20.** 1:1 (Ask clause contradicts the guard question and Not-for), 2:2, 3:2, 4:2, 5:1 (one transferable rule, duplicated in Verification), 6:2, 7:2, 8:2, 9:1 (repeated question limit and Rule 4 repetition), 10:2.

### 111 versatility

**Description and boundary:** Clear task-role framing; the Ask clause ("which roles differ in outcomes, not input variants") is a useful discriminator against generality. Not-for names generality and reusability; Use when adds functionality.

**Repository actions and design depth:** Concrete: separate read-only discrepancy handler, role-scoped execution context, bounded product claim. The sketch dispatches by task but has no context or capability parameter, so it does not show the "reset or explicitly transfer the permitted context" decision the Design step requires.

**Worked example:** Product revision, entrypoints, initial inventory, inputs, semantics, expected results, carried context, report state and owner are filled. Before (audit-as-import reports `[]` and mutates maple to 4), after carried-state trace, a stale-flag failing control and separate acceptance criteria are concrete and consistent. Rule 3 (product boundary) is not exercised.

**Three weakest passages:**

- `references/design-guide.md`: "run(task, input, inventory):" - No role-context object; the failing control's "stale import flag" cannot be reproduced from the sketch.
- `references/worked-example.md`: "role context ends" - Asserted, not shown as a mechanism (what is cleared and how the audit constructs its read-only context).
- `SKILL.md`: "Verify that the roles belong to the declared product boundary; separate tools in a catalogue do not by themselves make either tool versatile." - No fixture case; only design row 4 mentions it.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Count distinct accepted tasks, not switches or output labels; two import aliases do not establish an independent inventory-audit role. | functionality | Partly | Defining an operation by its result rather than its name transfers; counting distinct roles is versatility's acceptance. |
| 2. Keep a read-only role from implementing its result by performing the mutating role first; an audit that repairs stock has changed the task it was meant to serve. | generality | Specific | A family abstraction has one operation; protecting one role's effects from another's is role-specific. |
| 3. Verify that the roles belong to the declared product boundary; separate tools in a catalogue do not by themselves make either tool versatile. | reusability | Partly | Identifying which artifact a consumer really invokes transfers; the product-identity claim is versatility's. |
| 4. Make role-context handoff explicit; an audit must not inherit an import flag that authorizes writing its comparison input into the inventory. | reusability | Partly | Reusability's Rule 4 also forbids inheriting authority; sequential role switching in one product is the specific framing. |

Transfer counts: 0 transferable; 3 partly; 1 specific.

**Rubric score: 19/20.** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1 (repeated question limit), 10:2.

### 114 wrappability

**Description and boundary:** Triggers are realistic; the Ask clause ("whether the implementation and required behavior stay unchanged") targets the replaceability boundary; Not-for names replaceability and integratability; Use when adds extensibility. Clear.

**Repository actions and design depth:** Concrete: explicit outcome mapping including an unknown-variant branch, refusal before native invocation, no automatic replay, call-count tracing, source-identity check. The sketch is the most complete in the batch. "preserve an indeterminate result when appropriate" is undefined.

**Worked example:** Engine revision, operation, stock, inputs, missing/fault fixtures, envelope, unit domain, unsupported mode, trace and owner are filled. Before case (missing reported as reserved), a six-row comparison table with stock and call trace, a replay mutant (pen=1, two calls) and an insufficient-stock mapping. The closing sentence of the insufficient-stock section contradicts the sketch.

**Three weakest passages:**

- `references/worked-example.md`: "An implementation must add this native variant to the mapping rather than let a generic fallback imply success." - The sketch already maps `insufficient`, and its fallback returns `unresolved`, not success; the sentence suggests a gap that does not exist.
- `SKILL.md`: "avoid automatic replay and preserve an indeterminate result when appropriate." - "when appropriate" gives no condition; no example shows an indeterminate outcome.
- `SKILL.md`: "Invoke the retained public operation rather than duplicating its business logic in the wrapper; duplicated behavior can diverge while the engine remains idle." - Transferable to reusability (see table).

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Translate native outcomes by their actual meaning; a missing item and a failed engine call must not collapse into a successful structured response. | replaceability | Partly | A substitute must also preserve distinct outcomes for callers; translating a retained engine's outcomes is wrapper framing. |
| 2. Invoke the retained public operation rather than duplicating its business logic in the wrapper; duplicated behavior can diverge while the engine remains idle. | reusability | Transferable | Reusability Rule 3 (copied logic is a fork) is the same acceptance question. |
| 3. Keep wrapper retries from repeating an unproven-safe native mutation; an attractive new interface must not silently reserve the same stock again. | integratability | Transferable | Glue code that retries a non-idempotent call raises the identical duplicate-effect question. |
| 4. Refuse unsupported boundary requests before invoking the engine; inventing an asynchronous or bulk success does not expose a capability the native operation lacks. | functionality | Partly | Not advertising unsupported states transfers; refusing at a new boundary before the native call is wrapper-specific. |

Transfer counts: 2 transferable; 2 partly; 0 specific.

**Rubric score: 18/20.** 1:2, 2:2, 3:2, 4:2, 5:1 (two transferable rules, none specific), 6:2, 7:2, 8:2, 9:1 (repeated question limit), 10:2.

## Fix list

1. **All six skills, `SKILL.md` Workflow step 2 (Specify)** - Passage pair, for example in generality: "Ask at most three questions about the family, invariants, and allowed variation before changing the abstraction." followed by "State every assumption and proposed default to the user before building; ask at most three questions, and stop for the user's reply only when a decision goes beyond the smallest version." Defect: literal repetition of the question limit; unclear whether the Clarify guard question counts. Severity: should-fix. Fix: merge into one sentence per skill, keeping the skill's topics, for example "State every assumption and proposed default before building; ask at most three questions (the Clarify routing question excluded) about {topics}, and stop for the user's reply only when a decision goes beyond the smallest version." The merged text still satisfies `equivalent()` in `scripts/add_workflow_guards.py`; run `python -m unittest discover -s tests -v` afterwards.
2. **085 reusability, `SKILL.md` Rules of thumb bullet 3** - "Treat copied checker logic as a fork, not shared reuse; identify the executable artifact each consumer really invokes." Defect: transferable to wrappability. Severity: should-fix. Fix: delete it (the Verify step already says "If the new path runs a copied implementation, then report duplication") and add a reuse-specific rule: "Treat a shared-signature change that alters an existing consumer's result as a contract change both consumers must accept; reuse adaptation stops at the declared ledger."
3. **085 reusability, `references/worked-example.md` filled record** - "CLI output=ok" appears only in "After consumer outputs". Defect: undeclared output value. Severity: should-fix. Fix: add a record row "| CLI output with no findings | ok |".
4. **085 reusability, `references/worked-example.md` Failing controls** - Rule 4 and the Verification line "Check that reuse does not grant the new caller unrelated original-context privileges" have no case. Severity: should-fix. Fix: add a control: "Make revision birch read current_web_request.session.can_preview before checking. CLI preflight fails MissingWebContext; a fix that synthesizes a web session for the CLI also fails the explicit-authority rule. Remediation keeps the preview permission check in web/preview and check_rows takes no session."
5. **107 uniformity, `SKILL.md` Rules of thumb bullet 2** - "Apply the canonical convention to actual handlers as well as examples; documentation-only alignment leaves callers facing different peer contracts." Defect: transferable to conformance; already covered by Verify ("If only examples were renamed while handlers still diverge, then fail the peer-alignment claim"). Severity: should-fix. Fix: delete it and add: "Align the whole interaction of the canonical field (accepted range, missing-value result and error shape) on every peer, or record the difference as a named exception; identical names with different refusals still force callers to relearn each peer."
6. **107 uniformity, `references/design-guide.md` Canonical paging sketch** - "return canonical if canonical exists else alias". Defect: no result when both fields are absent. Severity: should-fix. Fix: insert before the return: "if canonical absent and alias absent: return MissingLimit" and change the note to "MissingLimit is the fixture's declared result; Ask the user for the real contract's missing-limit behavior."
7. **107 uniformity, `references/worked-example.md` Before peer divergence** - Only "Input {page_limit:2} yields products=[pen,book]." is given for products. Severity: note. Fix: add "Input {pageSize:2} yields products=MissingLimit before remediation" (or the actual fixture value) so the alias column of the after table has a before counterpart.
8. **107 uniformity, `SKILL.md` Use when / Don't use when vs `references/disambiguation-map.md` row 107** - Map: "use `simplicity` for reducing the number of mechanisms"; the skill never names simplicity. Severity: note. Fix: add a bullet "Route reducing the number of distinct mechanisms, rather than aligning peers on one, to `simplicity`." or update the map row to the standardization/consistency boundary the skill and eval use (map changes need the human-review note in the map header).
9. **109 variability, description** - "For editions, Ask the user: feature-combination rules, instance settings, or custom content?" Defect: options disagree with the routing question and the Not-for clause. Severity: should-fix. Fix: replace with "For editions, Ask the user: family combination rules, one instance's settings, or a live switch?" (resulting description: 345 characters, measured). Rebuild the index with `python scripts/build_index.py`.
10. **109 variability, `SKILL.md` Rules of thumb bullet 4** - "Encode each feature constraint with its direction; "export requires audit" still permits audit without export, unlike a mutual dependency." Defect: transferable to configurability, and repeated in Verification ("Preserve implication direction: ..."). Severity: should-fix. Fix: delete the rule (keep the Verification line) and add: "Keep a choice in the family model only if it binds before derivation for every member; a choice that differs per running instance belongs to configuration, not to the variant's feature set."
11. **053 generality, `SKILL.md` Done checklist item 3** - "Make legitimate variation visible in the model." Defect: not objectively checkable. Severity: should-fix. Fix: "List each variation dimension as a field of the shared model, with no member-name branch in the evaluator or its callers."
12. **053 generality, `references/design-guide.md` Interval sketch** - "value = record[rule.field]" / "if not finite_numeric(value):". Defect: no rule validation (finite numeric bounds, lower below upper) and no missing-field branch, though both are invariants/exclusions in the example. Severity: should-fix. Fix: add at the top of `contains`: "if not valid_rule(rule): return UnsupportedFamily" (numeric bounds, lower < upper, declared unit) and "if rule.field not in record: return UnsupportedFamily"; optionally add a worked-example row with lower=5, upper=2 returning UnsupportedFamily.
13. **053 generality, `references/worked-example.md` Caller branch negative** - "A mutant generic core handles both fields, but its caller chooses an entirely separate duration evaluator by field name." Defect: no inspection method. Severity: should-fix. Fix: append "Source inspection searches callers and adapters for comparisons against member names (for example field == duration) that select an evaluator; one such branch fails the record."
14. **053 generality, description** - "Ask the user which case family and common rule are intended if unstated." Defect: within-skill specification question instead of the sibling choice. Severity: note. Fix (optional): "Ask the user: one abstraction for related cases, reuse elsewhere, or distinct roles?" (resulting description: 343 characters, measured).
15. **111 versatility, `references/design-guide.md` Role-dispatch sketch** - "run(task, input, inventory):". Defect: no role context, so the Design-step reset rule and the stale-flag failing control are not shown. Severity: should-fix. Fix: "run(task, input, inventory): ctx = RoleContext(task, can_write = (task == "import"))"; pass ctx to both handlers; in the audit branch add "assert not ctx.can_write"; note that the context is built per call and never reused across tasks.
16. **111 versatility, `references/worked-example.md`** - Rule 3 (product boundary) has no case. Severity: note. Fix: add one line: "If audit were provided by a separate stock-checker tool, the claim is bounded to two products and inventory-tool alone is not versatile for audit."
17. **114 wrappability, `SKILL.md` Rules of thumb bullets 2 and 3** - "Invoke the retained public operation rather than duplicating its business logic ..." and "Keep wrapper retries from repeating an unproven-safe native mutation ...". Defect: both transferable (reusability, integratability); no specific rule remains. Severity: should-fix. Fix: keep their content in Verification ("Confirm native-source identity", "Count native invocations") and Design step 3 (replay), and add two wrapper-specific rules: "Leave business preconditions to the native operation; validate only boundary syntax in the wrapper, so availability and stock rules are not reimplemented differently at the new interface." and "Map one boundary request to the declared native invocation pattern; splitting or batching calls inside the wrapper changes native effects even when every call succeeds."
18. **114 wrappability, `references/worked-example.md` Insufficient-stock mapping** - "An implementation must add this native variant to the mapping rather than let a generic fallback imply success." Defect: contradicts the sketch, which already maps `insufficient` and whose fallback returns `unresolved`. Severity: should-fix. Fix: "The sketch's explicit insufficient branch is required; without it the result falls to unresolved/unknown-native-outcome, which is not success but loses the rejection reason."
19. **114 wrappability, `SKILL.md` Workflow step 3** - "preserve an indeterminate result when appropriate." Defect: no condition. Severity: should-fix. Fix: "If the native call's completion cannot be observed (for example a lost response), return an unresolved result carrying the native request reference and do not retry; Ask the user for the reconciliation path."

Totals: 0 must-fix, 15 should-fix, 4 notes.

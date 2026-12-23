# Batch 16 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 16 in `nfr-list.json`: 021 complexity-interacting-complexity, 022 composability, 034 decomposability, 045 expressiveness, 091 simplicity and 094 structuredness. It also covers every file under their `references/` directories and their `evals/NNN-slug.json` files. The contract is CONTRIBUTING.md, the quality rubric, the disambiguation map and the standards allowlist. `reviews/batch-9-audit.md` was read only as a format model. No other review file was used as evidence. This is an agent review, not an independent human or blinded evaluation. No skill, eval, catalogue, index, validator or threshold was changed.

- **Composability routes a new plugin contract to the wrong sibling.** It says "Route a new plugin contract to `extensibility`". The map gives `extensibility` "plugin or hook contract adequacy" and says to use `extendability` "when that contract must first be created". This is the only must-fix defect in the batch.
- **The sibling sets in descriptions, Use-when lists and guard questions do not match in three skills.**
  - Complexity: the description says "Not for ... locating one execution defect (see debuggability)". The Use-when list routes to `modifiability` and `analyzability` instead, and the guard's third option ("bounding the work for one edit") is modifiability. The Clarify handoff only covers siblings "in Use when / Don't use when", so an agent cannot hand off to debuggability.
  - Expressiveness: the description and the map name `conciseness` as the nearest sibling. The guard question offers formality and generality but not conciseness.
  - Simplicity: the description's Ask clause ("Ask the user which mechanism lacks a requirement before routing complexity complaints") is a different question from its guard.
- **Two description Ask clauses are doubtful.** Expressiveness ("Ask the user which meaning cannot be expressed.") is an unconditional intake question, not a disambiguation. Simplicity's clause is hard to parse and contradicts the guard. Decomposability's clause is conditional and matches its guard, so it is sound.
- **Several promised branches are not exemplified.**
  - Complexity's trigger "these flags change each other" and its "supported-combination decision record" row: the fixture flags are "independently false or true".
  - Composability's ordering rule.
  - Decomposability's invariant/coordination branch. The example states it has "no cross-part mutable invariant".
  - Structuredness's role-owned interface (dependency inversion) branch.
- **The facade rule appears in two skills.** Complexity Rule 3 and Simplicity Rule 3 both say a facade hiding a dependency does not remove it. Structuredness's runtime-cycle and exception-scope rules repeat Complexity's registration cross-check and Conformance's exception scoping. 6 of 24 rules are transferable.
- **The Specify step repeats itself in all six skills.** A skill-specific "Ask at most three ... questions" sentence is followed by the shared guard sentence that repeats "ask at most three questions".
- **Strengths:**
  - Every design guide has 4 decision rows (observed evidence, intervention, trade-off, verify) and a sketch an agent can apply.
  - Every worked example fills its inputs, shows a failing before state, a remediation, an after state and a mutant/control.
  - Causal language is careful throughout, for example "The repeated-state stop is a fixture inspection guard, not production behavior".
  - No standard is cited (none of these ids is allowlisted for any standard).
  - Numeric fixture values are labeled illustrative.
  - Guard sentences match the eval routing questions, and `tests/test_routing_guard.py` passes.

## Structure and description measurements

Line counts include blank lines. Body excludes frontmatter. Combined is the full SKILL.md plus all reference files. These are authoring counts, not system targets. They were measured with a script that parses the folded description and counts bullets under each heading.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 021 complexity-interacting-complexity | 258 | 120 / 125 | design-guide.md: 38; worked-example.md: 70 | 233 | 4 / 7 / 4 |
| 022 composability | 256 | 121 / 126 | design-guide.md: 39; worked-example.md: 80 | 245 | 4 / 7 / 5 |
| 034 decomposability | 328 | 119 / 124 | design-guide.md: 35; worked-example.md: 78 | 237 | 4 / 7 / 4 |
| 045 expressiveness | 304 | 122 / 127 | design-guide.md: 36; worked-example.md: 74 | 237 | 4 / 7 / 4 |
| 091 simplicity | 337 | 122 / 127 | design-guide.md: 35; worked-example.md: 76 | 238 | 4 / 7 / 4 |
| 094 structuredness | 278 | 125 / 130 | design-guide.md: 38; worked-example.md: 75 | 243 | 4 / 8 / 5 |

All six have exactly 4 rules, the minimum of the 4-6 band. Selected validation reported 12 skills checked (batches 15 and 16) and 0 errors. The description heuristic (`check_descriptions.py`) reports "This feels overengineered." as unresolved (no keyword signal) for both 021 and 091, and reports `structuredness <> uniformity` as a no-signal pair. These are heuristics, not routing accuracy.

## Per-skill findings

Transferable means the whole bullet could serve the named sibling unchanged, including with a swapped noun. Partly means the technique transfers but the acceptance framing would need changing. Specific means the sibling has a different acceptance question. Rubric items follow `references/quality-rubric.md` (0-2 each).

### 021 complexity-interacting-complexity

**Description and boundary:** "Maps interaction burden" with flag, callback and path triggers matches the map ("an explicitly assessed reasoning or coordination burden"). The simplicity pointer is right. The debuggability pointer has no counterpart in the body, and the modifiability sibling in the guard question is not named in the description.

**Repository actions and design depth:**
- The skill supports concrete code changes: separating refresh from persistence, replacing scattered flag checks with a supported-combination record, giving an ordering decision a coordinating boundary, and documenting or removing facade-hidden edges.
- The `save()` phase sketch can be applied directly, and the skill warns that registrations must be inspected.
- The reachability record is a field list with no filled multi-flag constraint.

**Worked example:**
- Filled: operation, initial store/cache/notices, flag domain, the three required effects, the old callback, the trace boundary and the owner.
- The before ledger has the four flag combinations, and the after table resets state on each run. A failing control reattaches the subscription.
- The note on reordering ("this fixture permits that order and has no notification observer") is honest.
- Gap: the flags never constrain each other. The only interaction is refresh-enabled reentry, and the notify flag merely repeats under it. "these flags change each other" is therefore not demonstrated.

**Three weakest passages:**

- `SKILL.md` description: "locating one execution defect (see debuggability)". Use when routes to `modifiability`/`analyzability` instead, so the Clarify handoff cannot reach debuggability.
- `references/worked-example.md`: "Supported flag values | refresh and notify independently false or true". There is no cross-flag constraint, so the coupled-flag branch (trigger, design row 2, Rule 4) is not shown.
- `SKILL.md` Specify: "eliminate unexplained reentry obligations". The no-target default only covers callback reentry. A coupled-flag or shared-ordering request gets no default acceptance.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Distinguish possible dependency edges from reachable interaction paths; a flag combination can make a syntactic cycle irrelevant or activate a hidden one. | analyzability | Partly | Analyzability's "model actual consumption, not component co-location" is the same evidence discipline. Flag-conditioned reachability is complexity framing. |
| 2. Track callback reentry separately from call count; repeated entry can introduce a termination obligation that a shorter static graph conceals. | simplicity | Specific | Simplicity decides whether a mechanism is needed, not what termination obligations reentry creates. |
| 3. Keep shared decisions visible across module boundaries; moving a dependency behind a facade does not remove the need to coordinate that decision. | simplicity | Transferable | Simplicity Rule 3 ("concealment does not remove the mechanism") is the same acceptance question. |
| 4. Do not equate fewer branches with a smaller supported state space; independent choices and cross-choice constraints determine the cases that need reasoning. | simplicity | Specific | Fewer mechanisms is simplicity's goal. State-space size from cross-choice constraints is this skill's question. |

Transfer counts: 1 transferable; 1 partly; 2 specific.

**Rubric:** 1:1, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **17/20**.
- Item 1 (1): the description's sibling (debuggability) does not match the body or guard siblings.
- Item 5 (1): the facade rule is duplicated in simplicity.
- Item 9 (1): the Specify step repeats itself.

### 022 composability

**Description and boundary:** Behavior preserved when joining components, three triggers (stream closing, shared stream, error handling) and the integratability/additivity pointers match the map. The guard question covers both siblings, but the extensibility pointer in Use when contradicts the map (see the first finding).

**Repository actions and design depth:**
- The skill supports making resource ownership explicit (borrowed mode), adding a checked adapter for an unmet precondition, fixing a required order, and returning the primary error with a separate cleanup finding.
- The borrowed-stream sketch uses `try ... finally: owner_close(stream)`, which is exactly the construct that can mask the primary error in many languages. The text admits this ("not a complete error envelope") but supplies no envelope sketch, although the example depends on dual-error reporting.

**Worked example:**
- Filled: stages, owner, initial stream, per-stage behavior, whole-success result, primary and secondary failure cases, boundary error policy and owner role.
- It shows the failing local-success/whole-failure trace, the after trace, a body-failure control, a body-failure-plus-close-failure control (the primary error is kept and the stream is reported unresolved), and a failing mutant.
- Gap: ordering (Rule 3, design row 3) has no case.

**Three weakest passages:**

- `SKILL.md`: "Route a new plugin contract to `extensibility` when extension admission is the concern." This is wrong per the map, where creating a contract belongs to `extendability`.
- `references/design-guide.md`: "finally:\n        owner_close(stream)". The sketch shows the masking-prone construct while the skill's Rule 4 forbids masking. No primary/cleanup envelope is shown.
- `SKILL.md` Rule 3: "Define whether order changes the whole result before rearranging stages". There is no reordering trace in the example to show the non-commuting case.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Match a downstream stage's preconditions to the actual upstream guarantees; compatible-looking signatures do not establish a valid join. | integratability | Partly | Integration work also needs real interfaces. Preserving behavior through a precondition/guarantee match is composability framing. |
| 2. Keep borrowed-resource cleanup with the declared owner; a stage that closes its output can invalidate the next stage even after producing locally correct data. | integratability | Specific | Integratability counts assembly effort and bindings. Resource lifetime across a join is composability's question. |
| 3. Define whether order changes the whole result before rearranging stages; individually valid transformations need not commute. | additivity | Partly | Additivity computes residuals "for each supported application order". Here the whole result under reordering, not summed contributions, is accepted. |
| 4. Preserve the original stage failure at the assembled boundary when cleanup also fails; reporting only the cleanup error changes the chain's failure contract. | integratability | Specific | Integratability does not define a combined failure contract. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric:** 1:2, 2:1, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 2 (1): the extensibility/extendability boundary is wrong per the map.
- Item 9 (1): the Specify step repeats itself.

### 034 decomposability

**Description and boundary:** Separating responsibilities into independently usable parts, three triggers, a conditional Ask clause ("splitting duties vs organizing imports") and the structuredness/composability pointers match the map and the guard question. This description is sound.

**Repository actions and design depth:**
- The skill supports replacing private-field reads with an inert boundary value, assigning state ownership, moving construction to the caller, and refusing a process split that divides an invariant.
- The `calculate_invoice`/`render_invoice` sketch can be applied directly.
- The invariant/coordination branch, which is in the Design step, Rule 3, design row 4 and Failure mode 4, has guidance but no demonstration.

**Worked example:**
- Filled: original object, lines, initial billing state, both responsibilities, whole output, boundary value, ownership, coordination and owner.
- It shows the failing file-only extraction (`BillingNotInitialized`), separate billing-only and render-only traces, a missing-field negative, a consumed-field check (400) and a coupling mutant (a wrapper reading the private total).
- There are no causal over-claims. The Limits section correctly excludes service separation.

**Three weakest passages:**

- `references/worked-example.md`: "The example has no cross-part mutable invariant, transaction, or remote boundary." The branch the body promises in four places has no example.
- `SKILL.md` Rule 2: "Pass the information a responsibility needs through its boundary rather than handing it the original object's entire private state." Unlike the other rules, it gives no consequence. As written it is generic encapsulation advice.
- `references/worked-example.md`: "All numbers are illustrative fixture values; confirm with the user/stakeholder before using them as acceptance examples." This is filler. Line 5 already says the amounts are fixture values, not a policy.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Cut by responsibility and state ownership, not by equal file sizes; a balanced file split can leave both halves dependent on the same hidden mutable object. | structuredness | Partly | Structuredness likewise rejects tidy layout as evidence. Cutting by state ownership is decomposability framing. |
| 2. Pass the information a responsibility needs through its boundary rather than handing it the original object's entire private state. | composability | Partly | Explicit boundary data helps any join contract. Using it as a separability criterion is decomposability's question. |
| 3. Keep an invariant with its actual state owner unless the proposed split supplies the coordination needed to preserve it; a new process boundary is not that evidence. | composability | Specific | Composability verifies an assembled chain. Whether a split may divide an invariant is decomposability's question. |
| 4. Challenge a split whose isolated fixture reconstructs the neighbor's internals; the test may have copied the coupling rather than removed it. | structuredness | Specific | A dependency-direction check has no isolated-fixture acceptance. |

Transfer counts: 0 transferable; 2 partly; 2 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:2, 6:2, 7:2, 8:2, 9:1, 10:2 = **19/20**.
- Item 9 (1): the Specify step repeats itself, and the example has a filler confirmation line.

### 045 expressiveness

**Description and boundary:** Representing distinctions a notation cannot yet express, three triggers and the conciseness/formality pointers match the map. There are two problems:
- The Ask clause is unconditional intake, not disambiguation.
- The guard question omits conciseness and adds generality, which the description does not name.

**Repository actions and design depth:**
- The skill supports adding a subject-relation tag, separate deny/absent forms, carrying parsed constructs into evaluation, and refusing unsupported tags rather than widening them.
- The `evaluate()` sketch can be applied directly. The migration boundary is explicit.
- Gap: effective results depend on a combining rule (inherited allow; no-decision denies when nothing is inherited) that appears only in prose and table cells, with no combining sketch.

**Worked example:**
- Filled: resource and owner, two actors, action, old representation and evaluator, new allow and negative forms, combining contexts, serialization, state and owner.
- It shows the failing collapse (both intentions serialize as one stored form), a four-row after table, an inherited-allow negative distinction, a dropped-subject parser failure, an unsupported tag and an explicit migration.
- Claims stay scoped ("does not establish a secure authorization implementation").

**Three weakest passages:**

- `SKILL.md` description: "Ask the user which meaning cannot be expressed." This instruction applies to every request. It does not separate expressiveness from a sibling and duplicates the Clarify step's second question.
- `evals/045-expressiveness.json` routing_question and the `SKILL.md` guard: "Is a needed distinction impossible to express, is existing notation ambiguous, or must one abstraction cover more related cases?" It omits conciseness, the map's and the description's nearest sibling. Use when routes verbose notation to conciseness, but the guard cannot surface it.
- `references/design-guide.md`: "A combining policy must define how no-decision and deny differ." The combining semantics the example's effective results depend on are never written as a rule or sketch.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Preserve distinct intentions through serialization; extra syntax is useless if its meaning collapses onto the same stored form. | formality | Partly | One meaning per label transfers. Representing a meaning that has no form yet is expressiveness framing. |
| 2. Give a needed restriction an explicit representation instead of requiring callers to infer it from an omitted field with unrelated meanings. | formality | Transferable | Formality's "state whether an omitted transition is forbidden, allowed, or unspecified" is the same acceptance question about omitted forms. |
| 3. Keep explicit denial distinct from absence of a rule when later composition assigns them different effects; collapsing them loses an intended policy choice. | formality | Partly | Formality separates an undefined expression from a false predicate. Here a new construct is added rather than an existing one interpreted. |
| 4. Trace each new construct through the interpreter to a distinct effect; syntax that parses but changes no evaluation adds no expressible meaning. | conciseness | Specific | Conciseness preserves an existing meaning while shortening it. This rule accepts only new effective meaning. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric:** 1:1, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **17/20**.
- Item 1 (1): the Ask clause is doubtful, and the guard question and description do not share a sibling set.
- Item 5 (1): Rule 2 is transferable to formality.
- Item 9 (1): the Specify step repeats itself.

### 091 simplicity

**Description and boundary:** Removing unjustified machinery, three triggers and the complexity/readability pointers match the map. The Ask clause is the weak point: it does not match the guard question ("removing unnecessary mechanisms, reducing interaction burden, or making the text easier to follow") and is hard to parse ("before routing complexity complaints"). The body's `extendability` pointer for creating a necessary extension contract is correct per the map.

**Repository actions and design depth:**
- The skill supports replacing registry or factory dispatch with a direct call, removing an empty lifecycle wrapper after a registration search, removing redundant internal paths, and refusing facades that still call the framework.
- The direct-path `export()` sketch preserves the refusal and the writer effect.
- The removal ledger fields (consumers, effects, substitute, accepted loss) are named but not shown filled for an external-consumer case.

**Worked example:**
- Filled: supported request, rows, format, exact payload, unsupported input, refusal, writer initial state and effect, registry and hook state, accepted future variants (none) and owner.
- It shows the before executed path, the after path with reset state, a failing reduction that drops the writer effect, a facade that still calls lookup, and a changed-purpose control.
- The claim that the mechanism is unneeded comes from the "consumer/effect ledger, not inferred from size". That is the right evidence discipline.

**Three weakest passages:**

- `SKILL.md` description: "Ask the user which mechanism lacks a requirement before routing complexity complaints." It differs from the guard question, and "before routing" is unclear about who routes what.
- `SKILL.md` Rule 2: "Do not keep a registry solely to anticipate unspecified future variants". It is the mirror image of Rule 1 and Failure mode 4, so three bullets state one decision.
- `SKILL.md` Verification: "focused behavior regression categories". "Categories" is vague. The worked example uses specific retained cases (payload, refusal, writer effect), and that is what Verification should name.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Remove a selection mechanism only when the supported purpose does not require selecting among alternatives; a currently unused hook can still have an accepted role. | complexity-interacting-complexity | Specific | Complexity maps interaction burden. Deciding whether selection is required is simplicity's question. |
| 2. Do not keep a registry solely to anticipate unspecified future variants; distinguish an accepted extension obligation from speculation before retaining it. | extendability | Specific | Extendability accepts an agreed change surface. Rejecting speculative machinery is simplicity's question. |
| 3. Prefer a direct fixed-path call over a new facade that merely hides the same unused dispatch machinery; concealment does not remove the mechanism. | complexity-interacting-complexity | Transferable | Complexity Rule 3 ("moving a dependency behind a facade does not remove the need to coordinate") is the same check. |
| 4. Keep every supported behavior while removing machinery; a smaller design that drops a required case has changed the requirement rather than simplified it. | conciseness | Transferable | Conciseness: "deleting the exception is a meaning change". This is the shared preserved-behavior safeguard, already in Verify step 4. |

Transfer counts: 2 transferable; 0 partly; 2 specific.

**Rubric:** 1:1, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **17/20**.
- Item 1 (1): the Ask clause is doubtful.
- Item 5 (1): two of four rules are transferable.
- Item 9 (1): Rules 1 and 2 overlap, and the Specify step repeats itself.

### 094 structuredness

**Description and boundary:** Enforcing dependency organization, three triggers (domain-to-web import, layer rules, hidden cycle) and the decomposability/uniformity pointers match the map and the guard question.

**Repository actions and design depth:**
- The skill supports returning a domain result and translating it at the web boundary, a role-owned interface wired at composition, including runtime registrations in the check, and binding exceptions to source, target, edge type and reason.
- The role-file sketch is concrete, and it labels its allowed and forbidden edges as local rules.
- The skill names "architecture-rule checks" only as a tool category, with no tool or flags claimed. This follows the contract.
- The interface/composition-root branch has no example.

**Worked example:**
- Filled: elements, role membership, allowed and forbidden edges, cycle policy, request, domain behavior, required web result, state, exceptions and owner.
- It shows the failing before graph (domain to delivery, plus a cycle), a directory-rename negative, a remediation, the after graph and outputs, and a dynamic-edge mutant.
- It correctly states that "correct behavior does not remove the organizational violations".

**Three weakest passages:**

- `SKILL.md` Rule 4: "Report a compliant layer graph only as evidence of dependency direction; it does not show that any part can run alone (see `decomposability`)." This is a boundary statement that repeats Verification ("Do not infer independent deployability from compliant layer direction.") and Failure mode 5.
- `references/design-guide.md`: "Introduce a role-owned interface and wire the implementation at composition". Workflow step 3 offers it as the alternative remedy ("introduce an appropriate domain-owned abstraction"), but no example shows its edges.
- `references/worked-example.md`: "The numeric amount is an illustrative fixture value; confirm with the user/stakeholder before using it as an acceptance example." This is filler. The amount is not a target.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Place boundary translation in the role that owns the external representation; domain code must not import delivery code merely to format its own result when the chosen direction rule forbids that dependency. | decomposability | Specific | Decomposability asks whether a part runs alone, not which role owns translation under a direction rule. |
| 2. Judge cycles against the declared edge types; removing an import cycle does not remove a runtime callback cycle hidden by registration. | complexity-interacting-complexity | Transferable | Complexity already requires "Cross-check dynamic edges with source subscriptions and callback registration", and its failing control is a reattached subscription. |
| 3. Keep exceptions on the actual forbidden relationship; a broadly exempt package can conceal new violations outside the approved organizational exception. | conformance | Transferable | Conformance verifies "exception scope matches the artifact and rule it names", and its design guide checks the same violation outside exception scope. |
| 4. Report a compliant layer graph only as evidence of dependency direction; it does not show that any part can run alone (see `decomposability`). | decomposability | Partly | This is the sibling boundary itself. It belongs in Use when/Verification, where it already appears, rather than in distinctive rules. |

Transfer counts: 2 transferable; 1 partly; 1 specific.

**Rubric:** 1:2, 2:2, 3:2, 4:2, 5:1, 6:2, 7:2, 8:2, 9:1, 10:2 = **18/20**.
- Item 5 (1): two of four rules are transferable.
- Item 9 (1): Rule 4 duplicates Verification and a failure mode, the example has a filler confirmation line, and the Specify step repeats itself.

## Cross-skill counts, evidence and limitations

All 24 rules were reviewed: 6 transferable, 8 partly and 10 specific. These are editorial judgments, not empirical model evaluations. Every workflow step contains an If/then decision, and every Clarify step opens with the eval routing question and directs reading the code and documents first. No external standard is cited. Fixtures are synthetic, and no runtime, production or stakeholder exercise was performed. The routing observations are reviewer judgment plus the repository heuristic. They are not a measured model routing run.

## Fix list

1. **022 composability**, `SKILL.md` Use when, "Route a new plugin contract to `extensibility` when extension admission is the concern." *Defect:* misroutes per the map; creating a contract belongs to `extendability`. **Severity: must-fix.** *Fix:* replace with "Route creating a new plugin or hook contract to `extendability`, and adequacy of an existing extension contract to `extensibility`."
2. **022 composability**, `references/design-guide.md` borrowed-stream sketch (`finally: owner_close(stream)`). *Defect:* the sketch shows the masking-prone construct, and the dual-error envelope is missing. **Severity: should-fix.** *Fix:* replace `run_chain` with:
   `primary = none`; `try: write_header(stream); write_report(stream); write_footer(stream) except error as e: primary = e`; `cleanup = owner_close_capturing(stream)  // returns error or none, never raises`; `if primary: return Failure(primary, cleanup_finding=cleanup)`; `if cleanup: return Failure(cleanup)`; `return Success`. Note that the last two branches follow the agreed boundary policy.
3. **022 composability**, Rule 3 and design row 3 (ordering). *Defect:* no example. **Severity: should-fix.** *Fix:* add "Reordering control" to the worked example. Reset the stream and run body before header: content="B|H|F", stream closed by caller. That fails whole success "H|B|F", so the required order header, body, footer is fixed at the composition boundary.
4. **021 complexity**, `SKILL.md` Use when vs the description pointer "(see debuggability)". *Defect:* the description's sibling cannot be reached by the Clarify handoff, and the guard's modifiability sibling is not in the description. **Severity: should-fix.** *Fix:* add the Use-when bullet "Route localizing one failing execution to `debuggability`." Change the description's Not-for to "Not for choosing fewer mechanisms (see simplicity), one edit's impact (see modifiability), or locating one execution defect (see debuggability)" (about 300 characters). Rebuild the index.
5. **021 complexity**, `references/worked-example.md`, "Supported flag values | refresh and notify independently false or true". *Defect:* the coupled-flag trigger and design row 2 are not demonstrated. **Severity: should-fix.** *Fix:* add a constraint "notify=true requires the notification to report the refreshed cache, so notify=true with refresh=false is unsupported". Show the before state, where scattered checks accept that combination and publish a stale cache, and the after state, where an explicit supported-combination record refuses it. The ledger then has three supported combinations and one refused.
6. **021 complexity**, `SKILL.md` Specify default, "eliminate unexplained reentry obligations". *Defect:* the default only covers the callback case. **Severity: should-fix.** *Fix:* "record every reentry, cross-flag constraint, and shared ordering decision for the selected scenario in the ledger, and remove or explicitly justify each".
7. **021 complexity**, `SKILL.md` Rule 3 (facade). *Defect:* duplicated with simplicity Rule 3 and Design step 3. **Severity: should-fix.** *Fix:* delete it. Design step 3 already states it. Replace it with "Record the termination condition for each reachable feedback path; a trace stop guard is an inspection boundary, not evidence that the real execution terminates." This comes from the design guide's reachability record.
8. **034 decomposability**, `references/worked-example.md` Limits, "The example has no cross-part mutable invariant, transaction, or remote boundary." *Defect:* the invariant branch promised in four places is not exemplified. **Severity: should-fix.** *Fix:* add an "Invariant control". Suppose a proposed split moves line editing to a separate part, with no coordination, after calculate_invoice returns total_minor=1000. An edit adds a line of 200, so the lines sum to 1200 while the view says 1000, which violates "view total equals the sum of its lines". The decision is to keep line editing and calculation under billing ownership (recalculate inside calculate_invoice) and reject the split until a coordinating boundary exists.
9. **034 decomposability**, `SKILL.md` Rule 2. *Defect:* it has no consequence and reads as generic advice. **Severity: note.** *Fix:* "Pass only the fields a responsibility consumes in its boundary value; handing it the whole original object lets it keep reading private state and silently restores the coupling."
10. **034 decomposability**, `references/worked-example.md`, "All numbers are illustrative fixture values; confirm with the user/stakeholder before using them as acceptance examples." *Defect:* filler. **Severity: note.** *Fix:* delete the two lines. Line 5 already labels the amounts.
11. **045 expressiveness**, description, "Ask the user which meaning cannot be expressed." *Defect:* a doubtful, unconditional Ask label. **Severity: should-fix.** *Fix:* remove it and use the characters for the sibling set: "Not for shortening adequate notation (see conciseness), setting precision alone (see formality), or covering more cases with one abstraction (see generality)." Rebuild the index.
12. **045 expressiveness**, `evals/045-expressiveness.json` routing_question plus the `SKILL.md` Clarify guard (and the two should_trigger clarifying_question copies). *Defect:* the question omits conciseness. **Severity: should-fix.** *Fix:* change all four to "Is a needed distinction impossible to express, is adequate notation merely verbose, is existing notation ambiguous, or must one abstraction cover more related cases?" Run `tests/test_routing_guard.py`.
13. **045 expressiveness**, `references/design-guide.md`, "A combining policy must define how no-decision and deny differ." *Defect:* the combining semantics that the example's effective results depend on are not written down. **Severity: should-fix.** *Fix:* add a `combine(local, inherited)` sketch: `if local == "deny": return deny`; `if local == "allow": return allow`; `if local == "no-decision": return inherited if inherited exists else deny`; `if local == "unsupported-rule": return refused`. Label it as the fixture's illustrative policy. It reproduces every effective result in the worked example.
14. **045 expressiveness**, `SKILL.md` Rule 2. *Defect:* transferable to formality. **Severity: should-fix.** *Fix:* replace it with "Refuse unknown or partially parsed constructs instead of widening them; a dropped qualifier must not silently become the broadest permission." This comes from design row 4 and the dropped-subject control.
15. **091 simplicity**, description, "Ask the user which mechanism lacks a requirement before routing complexity complaints." *Defect:* a doubtful Ask label that conflicts with the guard. **Severity: should-fix.** *Fix:* delete it. The description is then about 250 characters, and the existing Not-for pointers carry the boundary. Rebuild the index.
16. **091 simplicity**, `SKILL.md` Rules 3 and 4. *Defect:* both are transferable (Rule 4 is the shared preserved-behavior safeguard, already in Verify step 4), and Rule 2 mirrors Rule 1. **Severity: should-fix.** *Fix:* delete Rule 4. Rewrite Rule 3 as "Count a mechanism as removed only when it leaves the executed path; a renamed wrapper or facade that still calls lookup or factory fails the removal objective even with identical output." Add "Treat a documented registration API or extension point as a consumer even with zero in-repository registrations; confirm with its owner before removing it." Merge Rule 2 into Rule 1, or keep it if the count would fall below 4.
17. **091 simplicity**, `SKILL.md` Verification, "focused behavior regression categories". *Defect:* vague. **Severity: note.** *Fix:* "retained contract cases: required output, unsupported-input refusal, and lifecycle/writer effects".
18. **094 structuredness**, `SKILL.md` Rules 2, 3 and 4. *Defect:* Rules 2 and 3 are transferable, and Rule 4 duplicates Verification and Failure mode 5. **Severity: should-fix.** *Fix:* delete Rule 4. Move Rule 3 to Verification, where the done item "Attribute exceptions to their precise relationships" already covers it. Keep Rule 2 but frame it by role ("Count a registered runtime call from a forbidden role as the same forbidden edge; an import-clean graph is not a role-compliant graph"). Add "Assign every checked element to exactly one role before evaluating edges; an unassigned module leaves its edges unchecked, not compliant." and "Place an introduced interface in the role that the direction rule allows to own it; an abstraction living in the forbidden role keeps the violation." The second comes from the design guide's scope caution.
19. **094 structuredness**, `references/design-guide.md` row 2 (role-owned interface). *Defect:* no example of the dependency-inversion remedy that Workflow step 3 offers. **Severity: should-fix.** *Fix:* add a short section to the worked example. domain/calculate needs persistence and imports infra/store, which is forbidden. The remedy is a domain-owned `AmountStore` port with infra/store implementing it, wired in the composition root. The after edges are infra->domain (allowed, if added to the fixture rules) and composition->infra, with no domain->infra edge.
20. **094 structuredness**, `references/worked-example.md`, "The numeric amount is an illustrative fixture value; confirm with the user/stakeholder before using it as an acceptance example." *Defect:* filler. **Severity: note.** *Fix:* delete it, and fold "illustrative" into the header sentence.
21. **All six skills**, `SKILL.md` Specify: a skill-specific "Ask at most three ... questions about ..." sentence followed by the shared "State every assumption ... ask at most three questions, and stop ..." sentence. *Defect:* duplicated instruction. **Severity: should-fix.** *Fix:* merge them into one sentence per skill, for example (simplicity): "State every assumption and proposed default to the user before building; ask at most three questions, about the supported purpose, external consumers, and accepted future obligations, and stop for the user's reply only when a decision goes beyond the smallest version." This form passes `add_workflow_guards.equivalent(..., "Specify")`, so the script will not re-append the shared sentence.

Severity totals for batch 16: 1 must-fix, 16 should-fix, 4 notes.

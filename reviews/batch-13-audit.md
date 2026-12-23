# Batch 13 audit

## Basis and principal findings

This skeptical source review covers every skill assigned to batch 13 in nfr-list.json (055 installability, 062 localizability, 067 mobility, 069 nomadicity, 073 portability, 104 transferability), every file under each skill's references/, and the matching evals/NNN-slug.json. The authoring guide (CONTRIBUTING.md), rubric, disambiguation map and allowlist provide the contract; reviews/batch-9-audit.md was used only as a format model. No other review file was read as evidence. The audited text is the current working tree, which contains uncommitted edits adding the Clarify sibling-boundary guard and some description rewrites. This is an agent review, not an independent human or blinded evaluation. No skill, eval, catalogue, index, validator or threshold was changed.

- **Description-level "Ask the user" clauses are dubious and, in two skills, inconsistent with the Clarify guard.** Installability ("Ask the user: setup state, application behavior, or platform change?"), Portability ("Ask the user if platform differences vs installation alone is unclear.") and Transferability ("Ask the user: asset ownership, execution hosts, or data exchange?") carry a routing-time question in the description. CONTRIBUTING.md states agent hosts "have no separate 'ask' choice", so the clause cannot execute at routing time; the Clarify guard already does this work. Installability's options do not match its own routing_question (no `operability` option; "application behavior" maps to no listed sibling). Portability's clause omits the locale branch and uses all remaining description characters (350 of 350).
- **Nomadicity's Clarify guard hands off to a sibling that the named list does not contain.** The guard says "if the answer names a sibling in Use when / Don't use when, hand off to that skill", and its question offers "restoring a disrupted service", but Use when / Don't use when routes only `mobility` and `portability`. `recoverability` appears only in the description and Definition. The eval's near-miss for this answer is `recoverability`.
- **Mobility's fencing probe cannot fail.** The delayed old-path probe delivers a retired-generation acknowledgment for chunk ash, "already in the committed prefix". An unfenced implementation would also leave the prefix unchanged, so the probe does not demonstrate the Done item "Verify ownership and retired-path fencing during overlap."
- **Worked examples are generally well filled.** All six provide a filled input table, a failing "before" case and after-state outputs. Remaining gaps are secondary branches named as conditionals without filled outcomes: Installability's unowned-file removal, Portability's missing-capability profile, Nomadicity's revoked-authority case, Transferability's post-acceptance disposition failure, and Localizability's locale input parsing (an eval should-trigger prompt: "Support decimal-comma input for the chosen locale").
- **Rules of thumb mostly hold up under the transfer test.** Localizability and Transferability have no fully transferable bullet. Installability's ownership-ledger removal rule duplicates Compatibility's uninstall-ownership rule. Nomadicity's useful-action rule fits Recoverability unchanged.
- **No invented standards or unlabeled numbers were found.** Every worked example labels its values as illustrative and pairs them with "confirm with the user/stakeholder". Portability (id 73) is permitted to cite ISO/IEC 25010 generically, Installability (55) likewise; neither cites it, which is acceptable.

## Structure and description measurements

Measured with a script: line counts include blank lines; body excludes frontmatter; combined is the full SKILL.md plus all reference files. Description characters are the folded scalar after whitespace normalization (matches `scripts/validate_skills.py`, limit 350). Counts are authoring counts, not system targets.

| Id / slug | Description characters | Body / full | Reference lines | Combined | Rules / done / failure modes |
| --- | ---: | --- | --- | ---: | --- |
| 055 installability | 344 | 124 / 129 | design-guide.md: 41; worked-example.md: 79 | 249 | 4 / 8 / 5 |
| 062 localizability | 276 | 127 / 132 | design-guide.md: 35; worked-example.md: 83 | 250 | 4 / 8 / 5 |
| 067 mobility | 304 | 128 / 133 | design-guide.md: 34; worked-example.md: 68 | 235 | 4 / 8 / 5 |
| 069 nomadicity | 301 | 125 / 130 | design-guide.md: 30; worked-example.md: 80 | 240 | 4 / 8 / 5 |
| 073 portability | 350 | 125 / 130 | design-guide.md: 32; worked-example.md: 73 | 235 | 4 / 7 / 5 |
| 104 transferability | 341 | 127 / 132 | design-guide.md: 34; worked-example.md: 72 | 238 | 4 / 8 / 5 |

`python scripts/validate_skills.py --only 55,62,67,69,73,104,19,38,56,58,83,93`: 12 checked, 0 errors. Portability sits exactly at the 350-character limit. All six have four rules; five have the identical 4 / 8 / 5 triple. That is visible evidence of a shared template, but it does not show whether a particular count was chosen to fit the content.

## Per-skill findings

Transferable means the entire bullet could serve the named sibling unchanged. Partly means the technique transfers but the acceptance framing needs alteration. Specific means that sibling has a different acceptance question. Judgments use the repository's local conventions.

### 055 installability

**Description and boundary:** Clean install / partial upgrade / uninstall-retention triggers are natural and match the eval route prompts. The Not-for clause names portability and availability but not `operability`, which the routing_question and Use when both name. The embedded ask clause does not match the guard question (see principal findings).

**Repository actions and design depth:** Strong. The skill tells the agent to discover the existing install, journal owned resources, stage and then activate, register the launcher, and remove from the ownership ledger. Those are concrete packaging/setup-script changes, and the pseudocode sketch is usable. The guide honestly declines to promise filesystem atomicity. The retry path does not say whether an existing partial staged set is reused or discarded.

**Worked example:** All lifecycle inputs are filled (target, revisions, prerequisites, owned/user paths, failure point). It shows three constructed before-defects and after-states for fresh install and interrupted upgrade. The removal case is stated as expectations rather than an observed after-state, and the timing of the "new unowned" file is unfilled. There are no unsupported causal claims; defects are labeled "constructed".

**Three weakest passages:**

- `SKILL.md` description: "For startup failures, Ask the user: setup state, application behavior, or platform change?" - A routing-time question cannot execute from a description; its options do not match the routing_question ("operating an installed service" / `operability` is missing).
- `references/worked-example.md`: "A new unowned projects/note-birch with content keep-me must also remain." - This is an expectation, not an observed result. When the file is created relative to install and removal is not filled.
- `references/worked-example.md`: "A retry inspects the owned partial set, completes app-moss staging, and activates it." - It does not say whether the already-staged binary is trusted or restaged, which is the decision the interrupted-upgrade branch exists to teach.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do discover an existing installation before choosing the upgrade path; treating it as an empty target cannot define which older resources are replaced. | replaceability | Specific | Replaceability's acceptance is preserved caller contracts; discovering installed state to choose an upgrade path is an installation-lifecycle question. |
| 2. Do remove from an explicit ownership record, not by deleting a convenient parent directory that also contains user projects. | compatibility | Transferable | Compatibility's own rule ("Keep a neighbor's uninstall list inside its ownership boundary") says the same thing about a different noun. |
| 3. Do activate a coherent staged artifact set; changing the active entrypoint after only part of the new installation is present creates a mixed lifecycle state. | availability | Partly | Staged activation is also a deployment-continuity technique, but there the acceptance is service availability, not a coherent installed state. |
| 4. Do tie startup registrations to the installed resource set and its cleanup; a failed setup must not leave a launcher pointing at nonexistent app files. | compatibility | Specific | Launcher registration tied to install lifecycle is not a coexistence-interference question. |

Transfer counts: 1 transferable; 1 partly; 2 specific.

**Rubric (18/20):** 1 Description = 1 (ask clause inconsistent with guard; `operability` absent from Not-for); 5 Rules = 1 (one rule duplicates Compatibility). All other items 2.

### 062 localizability

**Description and boundary:** Triggers are natural and specific ("add a language without changing the code", "the decimal comma breaks our export"). The Not-for clause names portability and legibility, matching the guard. Definition names `comprehensibility`, but Use when does not route it; that is minor because the guard does not offer it.

**Repository actions and design depth:** Concrete code-level interventions: stable operation keys, complete named-placeholder templates, separate display versus machine serialization, and per-context locale binding. The resource-boundary sketch is directly implementable. The skill correctly refuses to invent real translations or regional rules. Input parsing (locale-formatted user input to canonical value) is mentioned only as "formatting/parsing boundaries" and "parse failures", with no decision row, sketch or pattern.

**Worked example:** Fully filled canonical record (minor units, calendar date, two synthetic profiles, templates, labels, missing-resource policy). The failing before-state output is shown literally (`amount_minor = "12,50"`), with an exact after-state machine record and human summaries, a leakage interleave probe and a missing-resource case. The decimal-comma input branch from the eval route prompt is not demonstrated. No unsupported causal claim.

**Three weakest passages:**

- `SKILL.md` Specification patterns: "**Formatting:** Display `{canonical_date_or_number}` using `{confirmed_locale_convention}`" - Covers display only. There is no measurable pattern for parsing locale-formatted input into the canonical value, though the eval routes "Support decimal-comma input".
- `references/design-guide.md`: "Round-trip the known date under that convention without guessing another one." - A round trip implies a parser, but none is specified or exemplified.
- `SKILL.md` Verification: "Check long messages and locale-specific glyph/layout needs with an actual renderer and qualified audience evidence where those claims are required." - It names no check category or example; this is an honest deferral but thin.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do use stable resource keys instead of translated strings in business decisions; changing a label must not change which operation the system selects. | portability | Specific | Portability isolates environment assumptions; translated labels used as identifiers are a locale-resource question. |
| 2. Do keep human locale formatting out of canonical machine fields; a display decimal separator must not rewrite the amount representation in an export contract. | interoperability | Partly | Preserving representation meaning across an exchange boundary transfers; the display-versus-canonical split is locale-specific framing. |
| 3. Do translate complete templates with named placeholders rather than concatenated word fragments; another resource must be able to reorder the supplied values. | comprehensibility | Specific | Reordering placeholders for another language's word order has no counterpart in concept explanation. |
| 4. When audiences select different locales, bind selection to each rendering context; changing one view's locale must not alter another audience's output. | configurability | Specific | The acceptance is locale-leakage between rendering contexts, not general setting scope. |

Transfer counts: 0 transferable; 1 partly; 3 specific.

**Rubric (19/20):** 4 Specification patterns = 1 (no input-parsing pattern despite parsing in scope and in eval route prompts). All other items 2.

### 067 mobility

**Description and boundary:** Triggers are natural and all upload-centred. The narrowed entrypoint ("active client work across network-path movement") is honest and declared in Definition. The Not-for clause names nomadicity and portability, matching the guard. Use when has its own "Ask the user what moves" bullet, which overlaps the guard but adds the useful transport-versus-task distinction.

**Repository actions and design depth:** Task identity moved out of connection objects, path-generation ownership, a readiness gate before retiring the old path, and reconciliation of pending input against acknowledged progress are concrete client-code changes. The sketch correctly disclaims physical-path guarantees. The fencing mechanism is named ("ignore_retired_generation_progress") but not specified.

**Worked example:** Filled (subject, task, chunks, prefix, generations, completion artifact, forbidden result, authorization, unresolved time budget). The before case is a clear failure (replacement upload-moss), and the after table is stepwise. The delayed old-path probe is vacuous (see below). The unavailable-path probe has no filled resulting state. No unsupported causal claim.

**Three weakest passages:**

- `references/worked-example.md`: "Its acknowledged chunk is ash, already in the committed prefix." - A stale ack for an already-committed chunk leaves the prefix unchanged with or without fencing, so this probe cannot detect the defect it is meant to test.
- `references/worked-example.md`: "Retain task context and report handoff pending/continuity unverified;" - No filled state: it does not say whether path-old is still owner, or whether birch/cedar are pending or sent.
- `SKILL.md` Specification patterns: "**Continuity bound:** The movement shall satisfy `{confirmed_interruption_budget}` measured at `{application_activity_boundary}`" - No method or example shows how interruption is observed at the application boundary; the fixture leaves "Time budget | unresolved".

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do bind the active task to application identity rather than the current network path; replacing a connection must not automatically create a replacement upload. | nomadicity | Partly | Nomadicity also separates task identity from location; its acceptance is post-pause resumption rather than an uninterrupted active task. |
| 2. Do hand ownership from the old path to the new one explicitly during overlap; keeping both paths connected does not authorize both to advance the task. | distributivity | Transferable | Stale-owner fencing during handoff is the same acceptance as Distributivity's "copying the data must not silently create another active owner"; only the noun differs. |
| 3. Do keep path reconnection inside the active task lifecycle when continuity is required; a successful suspend-and-reopen flow meets a different acceptance question. | nomadicity | Specific | This is the boundary that defines the pair. |
| 4. Don't retire the old path until the replacement meets its declared readiness condition; an early teardown turns a handover into an interruption. | replaceability | Partly | Make-before-break matches Replaceability's retirement gate; the acceptance here is activity continuity, not caller contracts. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric (18/20):** 5 Rules = 1 (handoff-fencing rule transfers to Distributivity); 6 Verification = 1 (the illustrated fencing check is non-discriminating). All other items 2.

### 069 nomadicity

**Description and boundary:** Clear resume-after-relocation triggers. The Not-for clause names mobility and recoverability. The body's Use when list omits recoverability, which breaks the guard's handoff instruction (principal findings).

**Repository actions and design depth:** Persist task identity/content/revision/pending changes, rebind endpoints through task identity, revalidate authority, and compare the base revision before applying saved writes. These are concrete client persistence and bootstrap changes, and the sketch is directly implementable. Conflict resolution is correctly left to project policy.

**Worked example:** One of the best filled in the batch: full record, failing before (login succeeds, empty draft), exact after state, and a changed-remote-state conflict with literal output. The missing-binding and revoked-authority branches are one-line conditionals without state. No unsupported causal claim.

**Three weakest passages:**

- `SKILL.md` Clarify: "uninterrupted work while moving, or restoring a disrupted service?", then Ask the user that question and, if the answer names a sibling in Use when / Don't use when, hand off to that skill." - The answer "restoring a disrupted service" names `recoverability`, which is absent from Use when / Don't use when, so the handoff cannot be executed as written.
- `references/worked-example.md`: "If the supplied current policy denies access, preserve local context and apply no write." - The revoked-authority probe (a design-guide verify row) has no filled before/after state.
- `SKILL.md` Clarify: "If the request requires no pause during movement, then clarify the `mobility` boundary rather than presenting a suspend/resume design as equivalent." - This repeats the guard's mobility branch two sentences later.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do make the suspension/resumption boundary explicit; a post-move reopened task cannot establish that the activity continued during the journey. | mobility | Specific | This is the defining boundary between the pair. |
| 2. Do save resumable task context rather than just a former network address; the address may reconnect while the user's actual work remains unavailable. | mobility | Partly | Mobility also keeps task identity outside transport, but it must keep the task active rather than restore it after a pause. |
| 3. Do rebind location-dependent handles through the saved task identity; restoring an old endpoint literally can select an unavailable or different resource. | portability | Partly | Per-environment resolution of location-bound values mirrors Portability's per-profile artifact root; here the acceptance is a resumed user task. |
| 4. Do verify a useful action on the resumed task, not merely successful login or link establishment; those events do not establish that saved work is usable. | recoverability | Transferable | Recoverability's eval case ("restored process starts but cannot serve its saved orders") has the same acceptance: useful restored work, not process or link start. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric (18/20):** 3 Workflow = 1 (guard handoff target missing from the list it points to); 5 Rules = 1 (useful-action rule transfers to Recoverability). All other items 2.

### 073 portability

**Description and boundary:** Triggers are natural. The Not-for clause names installability, localizability and mobility. The embedded clause "Ask the user if platform differences vs installation alone is unclear" is ungrammatical, omits the locale branch of the guard, and leaves no character headroom (350/350). Use when routes `replicability`, which the description does not mention; that is acceptable because the guard does not offer it.

**Repository actions and design depth:** A profile-specific artifact-root resolver, a capability check behind a platform boundary, rebuilt generated artifacts, and an adaptation ledger are concrete code/config work. The sketch is small but executable. Generated/native artifacts (Rule 4, a design-guide row and a Done item) have no example.

**Worked example:** Filled profiles, input, exact file text, before (artifact lands in scratch-store) and after table. Causation is properly limited ("isolates an implicit directory assumption, not a real host failure"). The failing-capability profile states the expected report but not the actual output.

**Three weakest passages:**

- `SKILL.md` description: "Ask the user if platform differences vs installation alone is unclear." - Agreement error ("differences ... is"); a routing-time ask cannot execute; it omits the localizability option that the guard offers.
- `references/worked-example.md`: "The capability check must report unsupported required output." - No filled result (error value, artifact-store state, scratch-store state) is shown for target-without-store.
- `references/worked-example.md`: "| Generated/native artifacts | none in this fixture |" - Rule 4 and the Done item "Exercise required generated artifacts or mark them unverified" are therefore unexemplified.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do express target support in required capabilities, not a host brand or label; a named target alone does not define the runtime operations this program needs. | installability | Partly | Installability also states target prerequisites; the cross-profile capability mapping is portability framing. |
| 2. Do keep target-specific resolution inside the declared adaptation boundary; edits to domain calculations must be reported as additional migration surface. | integratability | Transferable | Integratability's rule "Distinguish an adapter using public interfaces from edits to both components' internals; the latter changes the declared integration surface" is the same acceptance with a different noun. |
| 3. Do resolve required artifact roots explicitly per profile; an inherited working directory must not silently decide where the migrated application writes its output. | installability | Specific | Per-profile root resolution across environments is not a single-target lifecycle question. |
| 4. Do inspect environment-bound generated artifacts as part of the target profile; source-side build success cannot establish that those artifacts are usable there. | installability | Partly | "Check startup using the installed entrypoint, not a developer working tree" is the same evidence discipline; the cross-environment artifact contract is specific. |

Transfer counts: 1 transferable; 2 partly; 1 specific.

**Rubric (18/20):** 1 Description = 1 (ungrammatical, partial ask clause at the length limit); 5 Rules = 1 (adaptation-surface rule transfers to Integratability). All other items 2.

### 104 transferability

**Description and boundary:** The narrowed entrypoint ("project assets to new owners") is honest against the broader Definition. The Not-for clause names portability, interoperability and replicability. The ask clause matches the guard's three options, but it is still a routing-time ask with no host behavior. The trigger "preserve transfer links" is stilted.

**Repository actions and design depth:** Reference-closure packaging, a confirmed identity mapping, staged recipient import, an acceptance receipt, and source disposition only after acceptance are concrete export/import and ledger changes. The sketch orders responsibilities and explicitly disclaims distributed atomicity.

**Worked example:** Filled record (unit, owners, content, asset, mapping, transfer mode, coordinator, acceptance, failure policy). The failing before (handle-only export), literal recipient inspection after remediation, and three probes each name a result value. Post-acceptance disposition failure is a conditional without state. No unsupported causal claim.

**Three weakest passages:**

- `SKILL.md` description: "Ask the user: asset ownership, execution hosts, or data exchange?" - A routing-time question with no host behavior; the characters would be better spent on the sibling pointers or a natural trigger.
- `references/worked-example.md`: "If final disposition fails after acceptance, report pending disposition rather than a fully completed handoff." - Unfilled: it does not say who is the active owner and in what state team-fern is left.
- `SKILL.md` description: ""preserve transfer links"" - Not a phrase a user is likely to type. The eval route prompt "loses linked documents" suggests a more natural trigger.

| Rule | Nearest sibling | Verdict | Reason |
| --- | --- | --- | --- |
| 1. Do transfer the referenced-asset closure needed by the recipient, not only the root project record; source-only attachment handles do not make a usable handoff. | replicability | Partly | Dependency closure also matters for independent reconstruction; here the acceptance is a named recipient's use and ownership. |
| 2. Do use recipient acceptance of the transferred unit as the handoff boundary; successful package creation alone cannot establish that the recipient can use it. | replicability | Specific | Replicability asks whether an independent party reproduces a result, not whether a recipient accepts responsibility. |
| 3. Do separate source release from package creation; only the confirmed handoff policy can end the source's responsibility after the acceptance condition is met. | replaceability | Partly | This is analogous to the retirement gate, but responsibility release is not component substitution. |
| 4. Do map every source owner, assignee, and permission to a recipient principal or record it as unmapped; silently dropping one changes the transferred project. | interoperability | Partly | "Refuse unsupported representations explicitly rather than silently interpreting them" is the same refusal discipline; principal mapping is handoff-specific. |

Transfer counts: 0 transferable; 3 partly; 1 specific.

**Rubric (20/20):** All items 2. The ask clause and trigger wording are should-fix polish, not rubric defects.

## Fix list

1. **055 installability, `SKILL.md` description, "For startup failures, Ask the user: setup state, application behavior, or platform change?"**. Defect: routing-time ask that cannot execute, with options inconsistent with the routing_question (no operability). Severity: must-fix (misleading). Fix: replace the sentence with a sibling pointer and keep the length at or under 350, e.g. "...or "retain data on uninstall". Not for moving between execution platforms (see portability), deployment uptime (see availability), or runtime operator procedures (see operability)." Run `python scripts/build_index.py` afterwards.
2. **073 portability, `SKILL.md` description, "Ask the user if platform differences vs installation alone is unclear."**. Defect: ungrammatical routing-time ask, omits the locale option, consumes the last characters of the 350 limit. Severity: must-fix (misleading/ungrammatical in the routing surface). Fix: delete the sentence; the existing Not-for clause already names installability and localizability. Rebuild the index.
3. **069 nomadicity, `SKILL.md` Use when / Don't use when list**. Defect: the Clarify guard offers "restoring a disrupted service" and hands off "to a sibling in Use when / Don't use when", but `recoverability` is not listed. Severity: must-fix (unexecutable handoff). Fix: add the bullet "- Route restoring a crashed or disrupted service to its usable condition to `recoverability`." after the `mobility` bullet.
4. **067 mobility, `references/worked-example.md` "Delayed old-path probe", "Its acknowledged chunk is ash, already in the committed prefix."**. Defect: the probe passes with or without fencing (vacuous acceptance for the fencing Done item). Severity: must-fix. Fix: make the retired generation acknowledge a chunk the current owner has not yet committed, and show both outcomes, e.g. "After generation moss owns the task with committed prefix ash, deliver a generation-fern acknowledgment for birch. Unfenced: prefix becomes ash, birch although moss never sent birch. Fenced: the ack is ignored; prefix remains ash; birch stays pending for moss."
5. **104 transferability, `SKILL.md` description, "Ask the user: asset ownership, execution hosts, or data exchange?"**. Defect: routing-time ask with no host behavior (the Clarify guard already asks it). Severity: should-fix. Fix: delete the sentence; optionally replace the trigger "preserve transfer links" with "the recipient lost the linked documents".
6. **062 localizability, `SKILL.md` Specification patterns and `references/worked-example.md`**. Defect: locale input parsing (eval route prompt "Support decimal-comma input...") has no pattern or example. Severity: should-fix (thin/unfilled branch). Fix: add a pattern "**Parsing:** Input `{locale_formatted_value}` under `{confirmed_locale_convention}` shall parse to `{canonical_value}` or return `{explicit_parse_refusal}`, never `{guessed_alternate_convention}`." Add a worked-example case: alternate input "12,50" parses to amount_minor 1250, while ambiguous input "1.250" under the alternate profile is refused unless the supplied grouping rule says otherwise.
7. **067 mobility, `references/worked-example.md` "Unavailable-path probe", "Retain task context and report handoff pending/continuity unverified;"**. Defect: no filled resulting state. Severity: should-fix. Fix: add a literal state block: `task = upload-fern; owner generation = fern; path-old = retained where usable; committed = ash; pending = birch, cedar; result = handoff pending`.
8. **055 installability, `references/worked-example.md` "Removal case" and "Interrupted upgrade and retry"**. Defect: the unowned-file survival is an expectation without an observed state, and the retry does not say whether the partial staged binary is reused. Severity: should-fix. Fix: (a) say "Before removal, create projects/note-birch (keep-me) outside the ownership record" and add an after-removal state block listing `app/* absent; launcher-elm absent; projects/draft-ash = user-note; projects/note-birch = keep-me`. (b) State the retry decision, e.g. "the retry verifies the staged app-moss binary against the package record and restages it on mismatch".
9. **069 nomadicity, `references/worked-example.md` "If the supplied current policy denies access, preserve local context and apply no write."**. Defect: the revoked-authority branch is unfilled. Severity: should-fix. Fix: add a state block: `policy = deny user-elm on draft-fern; result = resume-denied; write_applied = no; local_pending = Note: inspect retained; remote = revision ash, Title: North`.
10. **073 portability, `references/worked-example.md` "Failing capability case"**. Defect: no actual output for target-without-store. Severity: should-fix. Fix: add `result = unsupported-capability: write artifact-store; artifact-store = empty; scratch-store = empty; migration = not complete`.
11. **104 transferability, `references/worked-example.md` "If final disposition fails after acceptance, report pending disposition..."**. Defect: unfilled state. Severity: should-fix. Fix: add `receipt = accepted; ledger = team-moss staged-accepted, team-fern active (disposition pending); result = disposition-pending` and state that no second acceptance is requested.
12. **069 nomadicity, `SKILL.md` Clarify, "If the request requires no pause during movement, then clarify the `mobility` boundary rather than presenting a suspend/resume design as equivalent."**. Defect: repeats the guard's mobility branch. Severity: note. Fix: delete the sentence, or shorten it to "Do not present a suspend/resume design as uninterrupted movement."
13. **055 installability, `SKILL.md` Rules of thumb bullet 2 "Do remove from an explicit ownership record..."**. Defect: transferable to compatibility (duplicate of its uninstall-ownership rule). Severity: note. Fix: move the bullet to Verification (it is already covered there by "Remove the app and inspect ... user-data retention"). Replace it with an installation-specific rule such as "Do keep the previous installed version runnable until the new set passes the installed-entrypoint startup check; a successful extraction is not an activation predicate."
14. **073 portability, `SKILL.md` Rules of thumb bullet 4 and Done item "Exercise required generated artifacts or mark them unverified."**. Defect: no example. Severity: note. Fix: either add a short worked-example row with a generated artifact that the source build produces and the target profile rejects (outcome: rebuild or mark unverified), or narrow the rule to "mark unverified when not exercised".

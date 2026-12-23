# Functional pass findings

Scope: make the catalogue installable and usable by real agent hosts, remove
ambiguity a loaded skill could not resolve, and repair open audit findings.
Frozen inputs were not changed: `evals/routing-key.json`, `evals/routing-prompts.json`,
`evals/results/`, and `evals/routing-run.json`. Evidence: `evals/functional-pass/`.

## Installation and discovery

- **Defect:** the Agent Skills format requires each folder name to equal the
  frontmatter `name`; every repository folder (`015-availability`) differs from
  its name (`availability`). README told users to copy the numbered folders.
- **Fix:** `scripts/install_skills.py` copies each skill to `<dest>/<name>/` with
  its references. It refuses to overwrite, and `--force` only replaces a folder
  that already holds the same skill. README, AGENTS.md, and CONTRIBUTING describe it;
  CI installs the full set; `tests/test_install.py` covers it.
- **Check:** all 115 installed folders match their names. In an end-to-end Codex
  run, skills were discovered from `.agents/skills` and loaded by name. Codex 0.163
  also loaded HEAD's numbered folders, so this fixes format compliance, not an
  observed Codex failure (evals/functional-pass/ab/, `numbered-v1`).

## Selector self-containment

- **Defect:** the selector required the checkout's `INDEX.md` and disambiguation
  map, so it failed when installed alone. Its description pointed to one arbitrary
  sibling (`performance-efficiency-time-or-space-bounds`) as "a single quality".
- **Fix:** `build_index.py` now writes `skills/000-nfr-selector/references/catalog.md`
  (every slug, category, and description with its exclusions); CI checks that it
  is current. The Workflow reads it first and uses the map only when available.
  The description now says to use the identified quality's own skill.
- **Check:** installed alone, HEAD's selector refused to answer without the bundle;
  the new selector ranked concerns from the fixture code (A/B run `s1`).

## Ambiguity handled by the loaded skill

- **Defect:** hosts load a skill from its description and have no "ask" option.
  Only 7 of 114 Clarify steps checked the sibling boundary, so a vague request was
  treated as the loaded skill's meaning.
- **Fix:** every NFR Clarify step now opens with its eval file's `routing_question`
  and an instruction to ask it and hand off when the answer names a sibling.
  `tests/test_routing_guard.py` enforces it; the template and CONTRIBUTING require it.
- **Check:** one end-to-end run on "Our service needs better uptime." loaded
  reliability and availability and asked which uptime outcome mattered.

## Descriptions and validation

- 62 descriptions were rewritten where the lead clause was cryptic ("Times user
  feedback", "Checks summed gains", "Shares one artifact") or over the limit. Every
  "Not for ... (see ...)" clause is unchanged except recoverability's
  "essential mission continuity", shortened to "mission continuity".
- Six descriptions exceeded the 350-character contract (caused by the earlier
  14-case repair). The validator enforced only 1024; it now enforces 350 and the
  Agent Skills name rules (lowercase, digits, single hyphens, at most 64).
- Blind routing, three replicates each: explicit 246/246/246 at HEAD, 246/247/247
  after; vague 44/30/35 at HEAD, 35/58/53 after (within noise); user_voice 17-19/20.

## Content repairs from open audits (batches 2 and 6-9)

- Negative-only acceptance gates were paired with the positive result they need,
  so denying or doing nothing cannot pass: accountability, auditability,
  susceptibility, dependability, safety, anonymity (now also cross-context joins),
  trustability, immunity, traceability, access control, confidentiality,
  integrity, security, and atomicity.
- Filled worked examples where the audits found the deciding mechanism missing:
  auditability (rule, exception, records, conditional answer), defensibility
  (held queued steps, signal-to-activation delay, clearance), trustability
  (literal corrected card and a decision probe), recoverability (timed trace with
  an interrupted, resumed replay), survivability (conflicting handback), maturity
  (shared cause versus coincident symptom), fault tolerance (epoch fencing),
  integrity (version check and signed origin), security (send-time policy check,
  fail-closed), confidentiality (policy narrowed while an export is queued), and
  modifiability (predicted versus rehearsed effort).
- Survivability no longer describes availability as all-journey accounting.
  Fault tolerance no longer says an empty fault exercise tests recovery.
  Agility and changeability gained concrete repository actions; changeability's
  handoff bound can no longer be met forever by recording a blocker.
- The 21 skills with three Rules of thumb gained a fourth rule, each derived from
  one of that skill's own failure modes that no rule prevented.

## Second round: independent audits, key adjudication, Claude A/B

- Batches 3-5 and 11-18 (72 skills) received independent audits in the batch-9
  format (`reviews/batch-{3,4,5,11,12,13,14,15,16,17,18}-audit.md`). Before fixes,
  six skills scored below 17/20 (comprehensibility, understandability,
  communicativeness, comprehensiveness, distributivity, integratability) and the
  fix lists held 27 must-fix items. Every must-fix and should-fix item was applied
  except edits to shared eval files, listed below. Post-fix scores are the fixers'
  estimates (19-20/20), not a second independent audit.
- The audits found that the Clarify handoff often had no target: 35 skills offered
  a sibling in their routing question that their Use when / Don't use when section
  never listed. Every such sibling now has a route bullet, and
  `tests/test_routing_guard.py` fails if a near-miss sibling is unroutable.
- The three-question limit was stated twice in every Specify step; it is now one
  sentence that still passes `scripts/add_workflow_guards.py`.
- Description "Ask the user" clauses whose options did not match the skill's
  routing question were rewritten to match or removed.
- The routing key's vague labels were adjudicated: 68 prompts whose own wording
  names one boundary now accept that skill or `ask` (`evals/key-adjudication.md`;
  the old key is in `evals/history/`). No prompt lost `ask`.
- `CLAUDE.md` imports `AGENTS.md` for Claude Code, and `AGENTS.md` now tells the
  agent to load the matching NFR skill before proposing a change.
- Claude Code A/B (Haiku, low effort, 160 sessions, blind judge; `evals/claude-ab/`):
  without project guidance HEAD and this version behave the same and skills are
  rarely loaded (vague: 8/30 and 6/30). With the `AGENTS.md` section in the
  project's `CLAUDE.md`, skills were loaded for 27/30 vague requests and the goal
  question was asked in 14/30 (versus 2/30), with explicit requests still 20/20.

## Not changed and still open

- The router instruction is unchanged. Key adjudication is a judgment by rule
  (documented per prompt), not a second human labeling.
- Audit transfer tests in batches 6-9 still find most rules usable by a sibling.
  Rules were not rewritten only to be exclusive; they are correct guidance.
- Accessibility and the pilots availability and privacy keep 7-8 rules, as in HEAD.
- Proposed shared edits not made: routing questions in `evals/024`, `029`, `045`,
  `009` and `110` JSON files, and the uniformity row of the disambiguation map
  (its header requires human review). The skill bodies handle those cases now.
- End-to-end evidence uses one synthetic fixture. Even with guidance, Haiku at low
  effort asked the goal question in only about half of the vague sessions.

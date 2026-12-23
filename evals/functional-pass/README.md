# Functional pass evidence (2026-12-22)

Evidence for the changes recorded in `reviews/functional-pass.md`. Nothing here
changes `evals/routing-key.json`, `evals/routing-prompts.json`, or `evals/results/`.

## Blind routing of the final descriptions

- `catalog-final.md`: the routing catalogue built from the final descriptions
  (selector first, then `nfr-list.json` order), with the same builder and stdin
  layout as `evals/routing-fixes-14/tools/` (`build_catalog.py work`, `make_stdin.py`).
- Prompts: `evals/routing-fixes-14/routing-prompts-blind.json` (510 prompts,
  `held_out` field removed; sha256 `560d6330…`).
- Runner: codex-cli 0.163.0, CLI default model (gpt-6-luna, reasoning effort none),
  the same command as `evals/routing-fixes-14/run.json`, fresh empty directory,
  ephemeral session, user config ignored, read-only sandbox. Stdin sha256 `38adfc18…`.
- `run-v2a`, `run-v2b`, `run-v2c`: raw router output, transcript, and score.
  Every transcript shows 0 tool calls.

| Group | HEAD (routing-fixes-14, 3 runs) | Final descriptions (3 runs) |
| --- | --- | --- |
| explicit (248) | 246, 246, 246 | 246, 247, 247 |
| vague (242) | 44, 30, 35 | 35, 58, 53 |
| user_voice (20) | see routing-fixes-14 | 18, 17, 19 |
| held_out (12) | see routing-fixes-14 | 10, 10, 11 |

Run-to-run noise in this setup is 29-52 flipped answers per 510 prompts, so the
vague difference (mean 36 to 49) is suggestive, not established. The explicit
group did not regress. The vague key expects "ask" for every vague prompt; the
current model mostly routes instead (see `evals/routing-fixes-14/vague-regression.md`).

## End-to-end use with installed skills (`e2e/`)

A throwaway fixture project (`e2e/fixture-server.py`: in-memory sessions and an
immediate-exit SIGTERM handler, deployed by restarting one process) received all
115 skills through `python scripts/install_skills.py --dest .agents/skills`.
Codex then ran each prompt once (`codex exec`, user config ignored except
`windows.sandbox="unelevated"`, read-only sandbox, ephemeral). `e2e/sessions.json`
keeps each prompt, the commands run, the agent messages, and the final answer,
with local paths replaced by `<fixture>` or `<path>`.

| Prompt | Skills read from `.agents/skills` | Outcome |
| --- | --- | --- |
| "Our service needs better uptime." | reliability, then availability | Read the code and asked which uptime outcome to prioritize (deployment continuity, an uptime measure, or fewer failures) |
| "Users get logged out every time we deploy. ..." | none | Found the in-memory session store; proposed persistent sessions |
| "Which NFRs matter for this service? ..." | nfr-selector with its catalogue, design guide, and example | Ranked availability, durability, and security from the code; deferred the rest |

These are single runs on one synthetic fixture. They show discovery, loading,
and the Clarify guard working once; they are not a success rate.
Earlier attempts without the Windows sandbox setting could not run any command
(`blocked by policy`) and are not counted.

## Objective HEAD versus working-tree facts (`compare-versions.md`)

`tools/compare_versions.py` computes every metric the same way for `git HEAD`
and the working tree, from files alone. Re-run it with
`python evals/functional-pass/tools/compare_versions.py .`. A "negative-only gate"
is a `gate: 0 ...` / `trial: 0 ...` sentence with no positive requirement
(", and", "with", or a clause after ";"), so doing nothing would pass it.
The maximum pairwise body 5-gram Jaccard moved from 0.056 to 0.073 (limit 0.35);
body lengths went from 114-175 to 119-180 lines (limit 250).

## A/B end-to-end runs (`ab/`)

The same fixture, prompt, and Codex settings for both arms. HEAD content was
installed with the new installer, so the comparison isolates content. One
run per prompt and arm: 23 sessions in `ab/sessions.json` (paths sanitized).

| Prompts | HEAD | Working tree |
| --- | --- | --- |
| 6 vague (`v1`-`v6`) | uptime: asked; others proposed or answered from code | the same pattern; `v4` declined to guess the intended fix |
| 4 explicit (`e1`-`e4`) | correct, scoped proposals | correct, scoped proposals |
| Selector installed alone (`s1`) | **failed**: asked for the bundle's INDEX.md | **worked**: ranked availability, then conditional durability and security, from the code |
| HEAD numbered folders copied as-is (`numbered-v1`) | Codex still loaded `015-availability` | not applicable |

Reading of these runs: the standalone selector fix changes observed behavior.
For single skills, no behavioral difference between the versions was observed
in this sample; the Clarify guard did not make the agent ask more often here,
and HEAD's uptime description already asked. Codex 0.163 tolerates the
folder/name mismatch, so the installer is a format-compliance fix, not a repair
of an observed Codex failure. One run per cell cannot show small effects.

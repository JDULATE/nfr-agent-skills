# Blind routing with Claude Haiku: HEAD versus working tree

The same blind protocol as `evals/routing-fixes-14/`, run with Claude Code instead of
Codex: `claude -p --model haiku --effort low --tools ""` from a directory outside the
repository, with `--setting-sources project --strict-mcp-config`. The input is the router
prefix from `evals/routing-run.json`, a catalogue of descriptions
(`tools/build_catalog.py`), and the 510 prompts of
`evals/routing-fixes-14/routing-prompts-blind.json`. The key is never shown to the router.

Haiku refused to emit all 510 decisions in one reply in 4 of 6 attempts, so replicates
come in two forms: one reply with all prompts (`head-r2`, `head-r3`, `work-r3`), or two
replies of 255 prompts each, merged (`head-r1`, `work-r1`, `work-r2`). Each file holds
only `id` and `choice`. Scored with `python scripts/score_routing.py <file>` against
the adjudicated key (`evals/key-adjudication.md`).

| Group | HEAD r1 / r2 / r3 | Working tree r1 / r2 / r3 |
| --- | --- | --- |
| explicit (248) | 246 / 246 / 246 | 246 / 243 / 243 |
| vague (242) | 180 / 171 / 170 | 174 / 190 / 158 |
| user_voice (20) | 17 / 15 / 15 | 16 / 16 / 18 |
| held_out (12) | 10 / 9 / 10 | 9 / 9 / 11 |

Explicit misses repeated in both arms (sustainability, immunity, availability prompts).
One miss was new and repeated: "Bound the implementation surface for refining this
existing computation..." went to `modifiability` in two working-tree runs. The
enhanceability description had lost HEAD's verb "Refines"; it was restored afterwards.
`catalog-work-before-enhanceability-fix.md` is the catalogue these runs used. The
other differences are within the run-to-run spread seen in both arms.

Limits: one model at low effort, three replicates per arm, and mixed reply sizes. The
fix was not re-measured.

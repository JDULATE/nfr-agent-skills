# Fourteen lexical near-miss cases: blinded routing check

Date: 2026-12-22. Base commit: `0ae41e3`.

The change under test adds scope words to the leading clause of ten skill descriptions. Those are accountability, attractiveness, effectiveness, enhanceability, extensibility, installability, modifiability, performance-efficiency-time-or-space-bounds, recoverability and uniformity. No "Not for" or "Ask the user" clause changed. The change was made for the 14 `route` NEAR-MISS cases reported by `scripts/check_descriptions.py`, and it lowers that count from 14 to 1. The remaining case is `085-reusability:near_miss[4]`. Its distinguishing words are already in the composability description in inflected form, so it was left unresolved.

This folder holds the evidence only. The description change itself is a separate, uncommitted working-tree change.

## Method

- Router: Codex CLI `codex-cli 0.163.0`, default model `gpt-6-luna` (reasoning effort `none`). The model name comes from the non-JSON `exec` header; the JSONL transcripts do not report it. No model override.
- Each run was a fresh, ephemeral session with user configuration ignored, a read-only sandbox, and an empty working directory outside the repository. No transcript shows a tool call.
- Input: the router instruction prefix from `evals/routing-run.json`, the full catalogue, and 510 unlabeled prompts. The answer key, eval labels and skill bodies were not supplied.
- Prompts: `routing-prompts-blind.json` is `evals/routing-prompts.json` with the `held_out` field removed.
- Catalogues: `catalog-head.md` is byte-identical to `git show HEAD:evals/routing-catalog.md`. `catalog-after.md` is built from the changed descriptions.
- Stdin: built by `tools/make_stdin.py`, which reproduces both sent inputs byte for byte. The historical runs did not record their file delimiters, so this layout is an assumption. It is the same in both arms.
- Replicates: 3 per arm, scored against the current `evals/routing-key.json`.

Exact arguments, input hashes, session ids, token use and result hashes are in `run.json`.

## Results

| Run | Explicit | Vague | User voice | Held-out | Vague prompts routed to a changed skill |
|---|---:|---:|---:|---:|---:|
| head | 246/248 | 44/242 | 18/20 | 11/12 | 23 |
| head2 | 246/248 | 30/242 | 18/20 | 12/12 | 23 |
| head3 | 246/248 | 35/242 | 17/20 | 11/12 | 24 |
| after | 247/248 | 25/242 | 19/20 | 12/12 | 26 |
| after2 | 247/248 | 48/242 | 17/20 | 11/12 | 22 |
| after3 | 246/248 | 62/242 | 18/20 | 12/12 | 21 |

- Noise: runs of the same catalogue disagree on 29 to 52 of 510 choices. Runs of different catalogues disagree on 29 to 47, the same range.
- Explicit: no consistent regression.
  - One explicit prompt (`r-c7db5126ce849eee`, expected immunity) is correct in all three after runs and in no head run. The change does not touch immunity or provability, so it is not attributed to the change.
  - One explicit prompt (`r-cc9ff733087bcd4d`) fails in one of three after runs. That is within the noise.
- Vague: the ranges overlap completely, 30 to 44 for head and 25 to 62 for after. Routing to the changed skills did not increase.
- Target prompts: the router already chose the expected skill for the 13 resolved target prompts in every head run, and still does in every after run.
- `run-head` returned one corrupted id (`r-3cda6a03c7b3b3`). `scripts/score_routing.py` rejects that file (`run-head/score.txt`). `tools/replicates.py` counts the prompt as missing.

Full replicate output: `analysis-replicates.txt`. A paired comparison of any two runs: `python tools/paired.py <repo> run-head/router-response.json run-after/router-response.json`.

## Conclusion

There is no measurable effect on real routing. The change improves only the lexical checker (14 to 1 `route` NEAR-MISS cases). This is a small sample of 3 replicates per arm, with run-to-run noise larger than any difference observed.

Vague accuracy in every run, head included, is far below the historical 147/242 in `reviews/routing-misses.md`. The change does not cause that gap. See `vague-regression.md`.

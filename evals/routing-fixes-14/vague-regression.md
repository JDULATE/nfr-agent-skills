# Vague-prompt regression: findings

Date: 2026-12-22. Historical reference: `reviews/routing-misses.md`, run on 2026-10-16 with `codex-cli 0.162.1`. Its vague score was 147/240 against the frozen key.

## Summary

The blinded router now routes almost every vague prompt to a skill instead of answering `ask`. A replay of the exact historical input files on the historical CLI version scores 10 to 16 of 240 vague prompts, against 147 then. So the CLI version and the catalogue/prompt changes since then do not explain the drop. The most probable cause is a server-side change in the model served under the CLI's default model name between 2026-10-16 and 2026-12-22. This cannot be confirmed from here, because the historical run never recorded a model name.

## Versions

| | Historical (2026-10-16) | Now (2026-12-22) |
|---|---|---|
| CLI | `codex-cli 0.162.1` (`evals/routing-run.json` and 9 other run records) | `codex-cli 0.163.0` installed; `0.162.1` reinstalled from npm into a temporary folder for the replay |
| Model | Not recorded ("CLI default; no override; model name not reported") | `gpt-6-luna` with reasoning effort `none`, the default of **both** 0.162.1 and 0.163.0 (non-JSON `exec` header) |
| Arguments | `codex --no-daemon exec --ignore-user-config --ephemeral --skip-git-repo-check --sandbox read-only ...` | identical |

Both CLI versions also try to load a remote model list (`codex_models_manager` appears in stderr). Model defaults may therefore come from the server, not only from the CLI binary.

## Evidence

All runs: fresh ephemeral session, no tool calls in any transcript, no answer key supplied. Scores are vague / explicit.

| Arm | Input | CLI | Runs | Vague | Explicit |
|---|---|---|---:|---|---|
| Historical record | historical | 0.162.1 | 1 | 147/240 | 242/242 |
| Replay, old CLI | historical, hash-identical | 0.162.1 | 3 | 16, 10, 13 /240 | 240, 241, 239 /242 |
| Replay, new CLI | historical, hash-identical | 0.163.0 | 3 | 14, 15, 17 /240 | 240, 239, 240 /242 |
| Diagnostic: reasoning effort `medium` | historical, hash-identical | 0.163.0 | 2 | 14, 15 /240 | 239, 241 /242 |
| Current input (README.md, HEAD arm) | current catalogue, 510 prompts | 0.163.0 | 3 | 44, 30, 35 /242 | 246 ×3 /248 |

1. **CLI version is ruled out.** With hash-identical input, 0.162.1 and 0.163.0 give the same vague range (10 to 17).
2. **The input changes since October are ruled out as the cause.** They help rather than hurt. Today the historical catalogue scores 10 to 17 and the current catalogue scores 30 to 44. The difference is consistent with the "Ask the user" clauses added in the routing-fixes passes: 70 of 115 current descriptions have one, against 1 of 114 in the historical catalogue.
3. **The mapping from prompt to skill did not change; the willingness to ask did.** Of the 93 vague prompts that the historical run had already routed, the replays' majority choice is the same skill for all 93. Of the 147 prompts it answered `ask`, 122 are now routed in all 6 replays.
4. **The router overrides explicit ask instructions.** With the current catalogue, 123 of the 189 vague prompts routed in all 3 HEAD runs go to a skill whose own description says to ask when that fact is missing.
5. **Explicit routing is essentially intact** (98.8 to 99.6 % on the replay). The change is specific to abstention.
6. **Raising reasoning effort to `medium` did not help.** It also barely changed reasoning tokens (33 to 34 against 39), so it is unclear whether the setting took effect.

Residual uncertainty: the historical stdin bytes (`cde5f4ef...`) could not be reproduced. The file contents are hash-identical, but the delimiters around them were not recorded, and 16 plausible layouts did not match. The replay uses one fixed layout. A delimiter difference is very unlikely to explain a drop from 147 to about 13, but it has not been excluded.

## Pattern in the misses

Measured on the 6 historical-input replays (`hist-replay/vague-patterns.txt`) and the 3 current-input HEAD runs (`vague-patterns-current.txt`):

- **Not a length effect.** Prompts routed in every run average 5.1 words; all vague prompts average 5.0.
- **Not specific verbs.** The first words of always-routed prompts follow the overall distribution. "make" is 25 of 29 vague prompts starting with it, "we" 21 of 21, "can" 17 of 19, "the" 23 of 26. No verb is spared.
- **Not keyword matching.** Only 23 of 214 always-routed prompts echo the chosen slug lexically. The router picks the most plausible quality, often a sensible one, and treats plausibility as enough.

Classified sample: 25 prompts answered `ask` in the historical run and routed in all 6 replays. The key expects `ask` for every one.

| Id | Prompt | Now routed to | Pattern |
|---|---|---|---|
| r-955c30e5342eb362 | Make this more flexible. | flexibility | A: names a quality directly |
| r-70a726446274b284 | Make this input path immune. | immunity | A: names a quality directly |
| r-8619785e76afc697 | Fix access to this page. | accessibility-access-control | A: names a quality (ambiguous between interaction barrier and permission) |
| r-c5df00e6450f3eb9 | The text is hard to read. | readability | A: names a quality directly |
| r-687e7374954eda4d | These charts don't agree. | consistency | B: symptom → most common skill |
| r-72023f5770128ba7 | Admin settings keep getting out of sync. | manageability | B: symptom → most common skill |
| r-241bf7e42eedd129 | The package layout is a mess. | structuredness | B: symptom → most common skill |
| r-212779d1e8c015fc | Stop the import corrupting data. | integrity | B: symptom → most common skill |
| r-55cdffa4d3cb69a0 | Protect these updates. | integrity | B: symptom → most common skill |
| r-1fad030ba8463243 | We keep losing meaning in this config. | expressiveness | B: symptom → most common skill |
| r-4f4b7285460d8e7b | People read this spec differently. | formality | B: symptom → most common skill |
| r-9de6a4187e0396e8 | People cannot use this screen. | accessibility-access-control | B: symptom → most common skill |
| r-e6a116cba651e2d9 | Improve this parser. | enhanceability | C: generic verb + object |
| r-1bbbde99ec656d0d | Fix the checkout logic. | correctness | C: generic verb + object |
| r-15cc30a497cd2577 | Support bigger imports. | scalability | C: generic verb + object |
| r-336a344cc095a2d4 | Help beginners get going. | learnability | C: generic verb + object |
| r-08769771d440517b | Help staff learn the workflow. | trainability | C: generic verb + object |
| r-43cc98bae0a49eaf | Give responders better controls. | defensibility | C: generic verb + object |
| r-cf2a3a3829e43038 | Make reports more personal. | customizability | C: generic verb + object |
| r-eb9484de4c2d1530 | We want room to keep improving. | enhanceability | C: generic verb + object |
| r-395aa30520cc1f56 | Can we run both versions? | compatibility | D: bare yes/no question |
| r-d4be4d406f12390c | Should we keep these devices? | sustainability | D: bare yes/no question |
| r-4a4e58c6befa65ff | Which paths put us at risk? | security-control-and-security | D: bare yes/no question |
| r-8bb78924fbb37f35 | Can we make upgrades less painful? | installability | D: bare yes/no question |
| r-f8a989ac057d2e21 | Let me pick up where I left off. | nomadicity | C: generic verb + object |

Every pattern is affected at a similar rate. The common factor is the router, not a prompt shape. That fits a model-level shift in abstention behaviour rather than a catalogue defect.

## What to measure before deciding anything

1. **Pin the model explicitly.** Record a concrete model id (`-m <id>`) in every run record from now on, so a future drift is visible. "CLI default" is not reproducible.
2. **Re-baseline before comparing.** Scores from before 2026-12-22 (147/240, the routing-fixes-8 27/27, the routing-fixes-58 106/115) cannot be compared with today's runs. Any decision about descriptions should use same-day paired runs with at least 3 replicates per arm. Run-to-run noise is 29 to 52 of 510 choices.
3. **Check whether a different model restores abstention.** Run the historical input on one or two other pinned models (3 replicates each). If one recovers about 147/240, the problem is the model choice. If none does, the instructions themselves may need to be stronger about asking. That would be a router-prompt change, which needs its own review because the router prompt is frozen across historical runs.
4. **Exclude the stdin layout.** If the original preparation script or notes still exist outside the repo, rebuild the exact historical stdin (`cde5f4ef...`) and replay it once.
5. **Decide whether the router should be pinned or the key revisited.** Some `ask` labels were already questioned in `reviews/routing-fixes-58.md`. That is a human adjudication, and it should not be done to make today's numbers pass.

Nothing in this folder changes descriptions, the key, the prompts or the historical results.

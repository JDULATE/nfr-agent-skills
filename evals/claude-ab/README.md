# Claude Code A/B: HEAD versus working tree, Haiku at low effort

This folder measures how Claude Code uses the skills in a real project. It does not
change `evals/routing-key.json`, `evals/routing-prompts.json`, or `evals/results/`.

## Setup

- Agent: Claude Code 2.1.356 headless (`claude -p`), model `haiku`
  (`claude-haiku-5-5` in every session), `--effort low`.
- Isolation: `--setting-sources project --strict-mcp-config --no-session-persistence`.
  Tools are read-only (`Read,Glob,Grep,Skill`), so no session could edit files.
  The machine's personal skills were also visible, the same for every arm.
- Fixture: `evals/functional-pass/e2e/fixture-server.py` as `src/server.py`, plus a
  three-line README (one process, deployed by restart, sessions in memory).
- Skills: installed into `<fixture>/.claude/skills` with the working tree's
  `scripts/install_skills.py`, so only skill content differs between `head` and `work`.
  Prompt `s1` runs with only `nfr-selector` installed.
- Arms:
  - `head`: skills from commit HEAD.
  - `work`: skills from the working tree, installed before the second audit-fix round.
  - `final`: same as `guided`, with the skills after the second audit-fix round.
  - `guided`: `work` plus a project `CLAUDE.md` holding the "Apply the skill" section of
    `AGENTS.md`, which is the consumer setup the README recommends.
- Five replicates per prompt and arm: 160 sessions in `sessions.json`. Local paths are
  replaced by `<fixture>` and `<path>`.
- Prompts: `prompts.txt` (six vague, four explicit, one selector).

Reproduce with:

```
python evals/claude-ab/tools/run_claude_ab.py . <workdir> <sessions.json> --reps 5
python evals/claude-ab/tools/run_claude_ab.py . <workdir> <sessions.json> --reps 5 --arms guided --only v1,v2,v3,v4,v5,v6,e1,e2,e3,e4
python evals/claude-ab/tools/judge.py <sessions.json> <grades.json>
```

## Grading

`tools/judge.py` sends each final answer, with its prompt but without the arm or the
skills loaded, to Haiku with no tools. It returns three fields (`grades.json`):

- `goal_question`: the answer asks which goal or meaning the user intends *before*
  committing to a change. Questions about implementation details (which store, which
  platform, which target) do not count. This is the behavior the Clarify step asks for.
- `asked`: any question that waits for a reply. This is a looser measure.
- `correct`: for explicit prompts and `s1` only, a fixed criterion per prompt.

"Skill loaded" is counted deterministically: a `Skill` tool call, or a `Read` of
`.claude/skills/<name>/SKILL.md`. A spot check of the judge's verdicts agreed with the
rubric.

## Results

| Measure | head | work | guided | final |
| --- | ---: | ---: | ---: | ---: |
| Vague prompts: a skill was loaded | 8/30 | 6/30 | **27/30** | 22/30 |
| Vague prompts: goal question before choosing a change | 3/30 | 2/30 | **14/30** | **16/30** |
| Vague prompts: tried to write a file | 23/30 | 23/30 | 11/30 | 10/30 |
| Explicit prompts: correct fix proposed | 20/20 | 20/20 | 20/20 | 19/20 (1 judge error) |
| Explicit prompts: a skill was loaded | 0/20 | 0/20 | 14/20 | 9/20 |
| Explicit prompts: asked a goal question (should not) | 0/20 | 0/20 | 0/20 | 0/20 |
| `s1` selector alone: grounded shortlist | 5/5 | 5/5 | not run | not run |

`final` is the `guided` setup rerun after the second audit-fix round, in
`sessions-final.json` and `grades-final.json`. Its one "incorrect" explicit answer
(`final-e1-r2`) proposes a persistent file-backed session store, which meets the
criterion; the judge marked it wrong. Between `guided` and `final`, goal questions
moved from 14 to 16 and skill loads from 27 to 22 out of 30: with five replicates,
both shifts are within run-to-run variation.

In `guided`, the skills loaded matched the request: `reliability` for "more reliable",
`usability` for "checkout easier", `performance-efficiency-time-or-space-bounds` for
"checkout performance", `durability` for storing sessions, and `availability` for
draining on shutdown.

## What this shows

- With Haiku at low effort and no project guidance, skill *content* made no measurable
  difference: HEAD and the working tree differ by one or two sessions out of 30. The
  model rarely loaded a skill on its own.
- The consumer instruction is what changed behavior. Telling the agent to load the
  matching NFR skill raised skill use on vague requests from 6/30 to 27/30, and goal
  questions from 2/30 to 14/30. It did not add questions to explicit requests, and it
  did not reduce correctness.
- Unlike the Codex run (`evals/functional-pass/ab/`), HEAD's selector also worked here
  when installed alone. The standalone-selector fix is therefore needed for Codex, not
  for Claude in this sample.
- Even when guided, about half the vague sessions picked an interpretation instead of
  asking. The skill rule is followed only partly at this model size and effort.

## Limits

- One synthetic fixture, five replicates, and a single model and effort level.
- The judge is a model. Its verdicts were spot-checked, not audited one by one.
- Tools were read-only, so many sessions tried to write and then reported a patch.
  Behavior with write access may differ.

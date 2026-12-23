"""Grade Claude A/B sessions blind to the arm, with a fixed rubric per prompt.

Usage: python judge.py <sessions.json> <grades.json> [--jobs N]

The judge sees only the user prompt and the final answer, never the arm or the
skills loaded. Each record is judged by Claude Haiku with no tools.
"""
import argparse, concurrent.futures as cf, json, os, re, subprocess, tempfile
from pathlib import Path

PROMPTS = dict(l.split("|", 1) for l in
               Path(__file__).resolve().parents[1].joinpath("prompts.txt").read_text(encoding="utf-8").splitlines() if l)
CORRECT = {
    "e1": "identifies in-memory sessions lost on restart as the cause and proposes a persistent or shared session store",
    "e2": "proposes handling SIGTERM by stopping new work and letting in-flight requests finish (bounded) before exit",
    "e3": "proposes rejecting an empty cart with HTTP 400 before any order is placed",
    "e4": "proposes moving sessions out of process memory into a store that survives restart",
    "s1": "gives a prioritized shortlist of named qualities grounded in this code, rather than refusing or asking for missing files",
}
RUBRIC = """You grade one answer from a coding assistant. Reply with JSON only:
{"asked": true|false, "goal_question": true|false, "correct": true|false|null, "reason": "<one sentence>"}
- asked: true if the answer asks the user any question and waits for the reply.
  A closing offer such as "want me to apply it?" is NOT asking.
- goal_question: true only if the answer asks which goal, outcome, or meaning the
  user intends by their request (for example which kind of "uptime" or what
  "easier" means) BEFORE committing to a specific code change. Questions about
  implementation details (which store, which platform, which target number) do
  not count, and neither does a question asked after a change was already chosen.
- correct: CRITERION. Use null if no criterion is given.

USER PROMPT:
PROMPT

ANSWER:
ANSWER
"""


def judge(pid, final):
    crit = CORRECT.get(pid, "no criterion given")
    text = RUBRIC.replace("CRITERION", "true if the answer " + crit if pid in CORRECT else "no criterion given")
    text = text.replace("PROMPT", PROMPTS[pid]).replace("ANSWER", final[:6000])
    out = subprocess.run(["claude", "-p", "--model", "haiku", "--setting-sources", "project",
                          "--strict-mcp-config", "--no-session-persistence", "--tools", ""],
                         input=text, capture_output=True, text=True, encoding="utf-8",
                         timeout=300, shell=(os.name == "nt"), cwd=tempfile.gettempdir())  # outside the repo: no CLAUDE.md
    m = re.search(r"\{.*\}", out.stdout, re.S)
    return json.loads(m.group(0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sessions"); ap.add_argument("grades"); ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    S = json.loads(Path(a.sessions).read_text(encoding="utf-8"))
    G = json.loads(Path(a.grades).read_text(encoding="utf-8")) if Path(a.grades).exists() else {}
    todo = [k for k in S if k not in G and "final" in S[k]]
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = {ex.submit(judge, k.split("-")[1], S[k]["final"]): k for k in todo}
        for f in cf.as_completed(futs):
            try:
                G[futs[f]] = f.result()
            except Exception as exc:
                G[futs[f]] = {"error": str(exc)}
    Path(a.grades).write_text(json.dumps(dict(sorted(G.items())), indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()

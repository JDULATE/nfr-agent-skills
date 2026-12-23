"""Run the HEAD-versus-working-tree A/B with Claude Code on one fixture.

Usage: python run_claude_ab.py <repo> <workdir> <out.json> [--reps N] [--jobs N] [--arms A,B] [--only ids]

Both arms get the same fixture (src/server.py, README.md) and the same prompts.
Skills are installed with the working tree's scripts/install_skills.py into
<fixture>/.claude/skills, so only skill content differs between arms. Prompt
s1 runs with only the nfr-selector skill installed. Claude runs headless with
read-only tools, project settings only, and no MCP servers. Local paths are
replaced by <fixture> and <path> in the saved sessions.
"""
import argparse, concurrent.futures as cf, json, os, re, shutil, subprocess, sys, tarfile, io
from pathlib import Path

README = ("# Order service\n\nTiny order service. It runs as one process and is deployed "
          "by restarting that process. Sessions live in memory.\n")
TOOLS = "Read,Glob,Grep,Skill"


def build(repo, work, arm, only_selector):
    root = Path(repo)
    if arm == "head":
        src = work / "src-head"
        if not src.exists():
            data = subprocess.run(["git", "-C", str(root), "archive", "HEAD"], check=True,
                                  capture_output=True).stdout
            src.mkdir(parents=True)
            tarfile.open(fileobj=io.BytesIO(data)).extractall(src)
    else:
        src = root
    fx = work / f"fx-{arm}-{'sel' if only_selector else 'all'}"
    if fx.exists():
        return fx
    (fx / "src").mkdir(parents=True)
    shutil.copy(root / "evals/functional-pass/e2e/fixture-server.py", fx / "src/server.py")
    (fx / "README.md").write_text(README, encoding="utf-8")
    cmd = [sys.executable, str(root / "scripts/install_skills.py"), "--root", str(src),
           "--dest", str(fx / ".claude/skills")]
    if only_selector:
        cmd += ["--only", "000"]
    subprocess.run(cmd, check=True, capture_output=True)
    if arm == "guided":  # the consumer setup README recommends: Apply section in CLAUDE.md
        agents = (root / "AGENTS.md").read_text(encoding="utf-8")
        section = agents[agents.index("## Apply the skill"):agents.index("The phased authoring")]
        (fx / "CLAUDE.md").write_text("# Project guidance\n\n" + section, encoding="utf-8")
    return fx


def sanitize(text, fx):
    for p in {str(fx), str(fx).replace("\\", "/"), str(fx).replace("\\", "\\\\")}:
        text = text.replace(p, "<fixture>")
    text = re.sub(r"[A-Za-z]:[\\/]+Users[\\/]+[^\\/\"'\s]+", "<path>", text)
    return re.sub(r"/(home|Users)/[^/\"'\s]+", "<path>", text)


def run_one(fx, prompt):
    cmd = ["claude", "-p", "--model", "haiku", "--effort", "low", "--setting-sources", "project",
           "--strict-mcp-config", "--no-session-persistence", "--tools", TOOLS,
           "--allowedTools", TOOLS, "--output-format", "stream-json", "--verbose"]
    out = subprocess.run(cmd, input=prompt, cwd=fx, capture_output=True, text=True,
                         encoding="utf-8", timeout=600, shell=(os.name == "nt"))
    steps, skills, final, meta = [], [], "", {}
    for line in out.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            meta["model"] = e.get("model")
        if e.get("type") == "assistant":
            for c in e["message"]["content"]:
                if c["type"] == "text":
                    steps.append({"message": c["text"]})
                elif c["type"] == "tool_use":
                    inp = c["input"]
                    steps.append({"tool": c["name"], "input": inp})
                    if c["name"] == "Skill":
                        skills.append(str(inp.get("skill") or inp.get("name")))
                    m = re.search(r"\.claude[\\/]+skills[\\/]+([a-z0-9-]+)[\\/]+SKILL\.md",
                                  json.dumps(inp).replace("\\\\", "\\"))
                    if c["name"] == "Read" and m:
                        skills.append(m.group(1))
        if e.get("type") == "result":
            final = e.get("result") or ""
            meta.update(cost_usd=e.get("total_cost_usd"), turns=e.get("num_turns"),
                        subtype=e.get("subtype"))
    rec = {"skills_loaded": sorted(set(skills)), "steps": steps, "final": final, **meta,
           "write_attempted": any(s.get("tool") in ("Write", "Edit") for s in steps)}
    return json.loads(sanitize(json.dumps(rec, ensure_ascii=False), fx))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo"); ap.add_argument("workdir"); ap.add_argument("out")
    ap.add_argument("--reps", type=int, default=5); ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--arms", default="head,work", help="head, work, guided (work + CLAUDE.md)")
    ap.add_argument("--only", default="", help="comma-separated prompt ids")
    a = ap.parse_args()
    work = Path(a.workdir); work.mkdir(parents=True, exist_ok=True)
    prompts = [l.split("|", 1) for l in
               Path(__file__).resolve().parents[1].joinpath("prompts.txt").read_text(encoding="utf-8").splitlines() if l]
    jobs = []
    for arm in a.arms.split(","):
        for pid, text in prompts:
            if a.only and pid not in a.only.split(","):
                continue
            fx = build(a.repo, work, arm, pid.startswith("s"))
            jobs += [(f"{arm}-{pid}-r{r}", fx, text) for r in range(1, a.reps + 1)]
    done = json.loads(Path(a.out).read_text(encoding="utf-8")) if Path(a.out).exists() else {}
    jobs = [j for j in jobs if j[0] not in done]
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = {ex.submit(run_one, fx, text): rid for rid, fx, text in jobs}
        for f in cf.as_completed(futs):
            rid = futs[f]
            try:
                done[rid] = f.result()
            except Exception as exc:  # keep going; record the failure
                done[rid] = {"error": str(exc)}
            Path(a.out).write_text(json.dumps(dict(sorted(done.items())), indent=1, ensure_ascii=False),
                                   encoding="utf-8")
            print(rid, done[rid].get("skills_loaded"), flush=True)


if __name__ == "__main__":
    main()

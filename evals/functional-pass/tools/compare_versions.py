"""Compare objective repository facts between git HEAD and the working tree.

Usage: python compare_versions.py <repo>
Every metric is computed the same way for both trees from files alone.
"""
import json, re, subprocess, sys, tempfile, shutil, os
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def export_head(dest):
    data = subprocess.run(["git", "-C", str(repo), "archive", "HEAD"], capture_output=True, check=True).stdout
    tar = dest / "head.tar"
    tar.write_bytes(data)
    subprocess.run(["tar", "-xf", str(tar), "-C", str(dest)], check=True)
    tar.unlink()
    return dest


def desc(text):
    m = re.search(r"description: >-\n(.*?)\n---", text, re.S)
    return " ".join(m.group(1).split()) if m else ""


def metrics(root):
    skills = sorted(p for p in (root / "skills").iterdir() if (p / "SKILL.md").is_file())
    nfr = [p for p in skills if not p.name.startswith("000")]
    texts = {p.name: (p / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n") for p in skills}
    m = {}
    m["skills"] = len(skills)
    m["folder name equals frontmatter name (copy as-is)"] = sum(
        re.search(r"^name: (.*)$", texts[p.name], re.M).group(1).strip() == p.name for p in skills)
    m["installer for Agent Skills layout"] = (root / "scripts" / "install_skills.py").is_file()
    m["descriptions over 350 chars (contract)"] = sum(len(desc(t)) > 350 for t in texts.values())
    m["validator enforces 350-char limit"] = "DESCRIPTION_LIMIT = 350" in (root / "scripts" / "validate_skills.py").read_text(encoding="utf-8")
    guard = 0
    for p in nfr:
        q = json.loads((root / "evals" / f"{p.name}.json").read_text(encoding="utf-8"))["routing_question"]
        step = re.search(r"^1\. Clarify:(.*?)^2\. Specify:", texts[p.name], re.M | re.S)
        guard += bool(step and q in " ".join(step.group(1).split()))
    m["Clarify step asks its sibling routing question (of 114)"] = guard
    sel = texts["000-nfr-selector"]
    m["selector works without repo root (bundled catalogue)"] = (root / "skills/000-nfr-selector/references/catalog.md").is_file() and "./references/catalog.md" in sel
    # A gate sentence is its "gate: 0 ..." line plus indented continuation lines up to
    # the next "Field:" line. It is negative-only unless it also states a positive
    # requirement (", and ...", "with ...", or a clause after ";").
    neg = 0
    for t in texts.values():
        lines = t.split("\n")
        for i, line in enumerate(lines):
            if not re.search(r"(?:gate|trial): 0 ", line, re.I):
                continue
            sentence = [line]
            for nxt in lines[i + 1:]:
                if not nxt.startswith("   ") or re.match(r"\s+[A-Z][\w /-]*:", nxt):
                    break
                sentence.append(nxt)
            text = " ".join(" ".join(sentence).split())
            if not re.search(r", and |\bwith |; ", text):
                neg += 1
    m["negative-only acceptance gates (pass by doing nothing)"] = neg
    def rules(t):
        s = re.search(r"## Rules of thumb\n(.*?)\n## ", t, re.S)
        return len(re.findall(r"^- ", s.group(1), re.M)) if s else 0
    m["skills with fewer than 4 Rules of thumb"] = sum(rules(t) < 4 for t in texts.values())
    unroutable = 0
    for p in nfr:
        cases = json.loads((root / "evals" / f"{p.name}.json").read_text(encoding="utf-8")).get("near_miss", [])
        sec = re.search(r"^## Use when.*?(?=^## )", texts[p.name], re.M | re.S)
        listed = sec.group(0) if sec else ""
        slug = p.name.split("-", 1)[1]
        unroutable += len({c["intended_sibling"] for c in cases if c.get("intended_sibling")
                           and c["intended_sibling"] != slug and f"`{c['intended_sibling']}`" not in listed})
    m["near-miss siblings missing from Use when (unroutable handoff)"] = unroutable
    def specify(t):
        s = re.search(r"^2\. Specify:(.*?)^3\. ", t, re.M | re.S)
        return " ".join(s.group(1).lower().split()) if s else ""
    m["Specify steps stating the three-question limit twice"] = sum(
        len(re.findall(r"at most three", specify(t))) > 1 for t in texts.values())
    m["consumer guide tells agent to load the matching skill"] = "load the matching NFR skill" in (root / "AGENTS.md").read_text(encoding="utf-8")
    m["CLAUDE.md for Claude Code"] = (root / "CLAUDE.md").is_file()
    m["test files"] = len(list((root / "tests").glob("test_*.py")))
    m["unit tests (def test_)"] = sum(f.read_text(encoding="utf-8").count("def test_") for f in (root / "tests").glob("test_*.py"))
    ci = (root / ".github/workflows/validate.yml").read_text(encoding="utf-8")
    m["CI steps"] = ci.count("- run:")
    m["reference lines (all skills)"] = sum(f.read_text(encoding="utf-8").count("\n") for p in skills for f in (p / "references").glob("*.md"))
    return m


tmp = Path(tempfile.mkdtemp(prefix="nfr-head-"))
try:
    head = metrics(export_head(tmp))
finally:
    shutil.rmtree(tmp, ignore_errors=True)
work = metrics(repo)
print(f"| Metric | HEAD | Working tree |\n| --- | --- | --- |")
for k in head:
    print(f"| {k} | {head[k]} | {work[k]} |")

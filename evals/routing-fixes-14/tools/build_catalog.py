"""Build routing-catalog.md from skill descriptions: at HEAD (git) or working tree."""
import json, subprocess, sys
repo, mode, out = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, repo + "/scripts")
from _common import frontmatter
from pathlib import Path
rows = [json.load(open(repo + "/selector.json", encoding="utf-8"))] + json.load(open(repo + "/nfr-list.json", encoding="utf-8"))
parts = []
for r in rows:
    rel = f"skills/{r['id']:03d}-{r['slug']}/SKILL.md"
    text = (subprocess.run(["git", "-C", repo, "show", "HEAD:" + rel], capture_output=True, check=True).stdout.decode("utf-8")
            if mode == "head" else Path(repo, rel).read_text(encoding="utf-8"))
    parts.append(f"- **{r['slug']}**: {frontmatter(text.replace(chr(13), ''))[0]['description']}")
Path(out).write_bytes(("\n\n".join(parts) + "\n").encode("utf-8"))

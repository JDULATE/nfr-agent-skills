"""Each NFR skill must ask its own sibling question before it proceeds.

Agent hosts load a skill from its description; they have no separate "ask"
choice. The Clarify step therefore has to raise the routing question that the
skill's eval file records, so a vague request is not silently treated as this
skill's meaning.
"""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from _common import load_catalog, skill_path


def clarify_step(text):
    match = re.search(r"^1\. Clarify:(.*?)^2\. Specify:", text, re.M | re.S)
    return " ".join(match.group(1).split()) if match else ""


class RoutingGuardTests(unittest.TestCase):
    def test_every_clarify_step_asks_its_routing_question(self):
        missing = []
        for row in load_catalog(ROOT):
            path = skill_path(ROOT, row)
            eval_path = ROOT / "evals" / f"{row['id']:03d}-{row['slug']}.json"
            if not path.is_file() or not eval_path.is_file():
                continue
            question = json.loads(eval_path.read_text(encoding="utf-8"))["routing_question"]
            step = clarify_step(path.read_text(encoding="utf-8"))
            if f'"{question}"' not in step or "Ask the user that question" not in step:
                missing.append(path.parent.name)
        self.assertEqual(missing, [])

    def test_every_handoff_target_is_listed(self):
        """A near-miss sibling must be routable from Use when / Don't use when."""
        missing = []
        for row in load_catalog(ROOT):
            path = skill_path(ROOT, row)
            eval_path = ROOT / "evals" / f"{row['id']:03d}-{row['slug']}.json"
            if not path.is_file() or not eval_path.is_file():
                continue
            cases = json.loads(eval_path.read_text(encoding="utf-8")).get("near_miss", [])
            text = path.read_text(encoding="utf-8")
            section = re.search(r"^## Use when.*?(?=^## )", text, re.M | re.S)
            listed = section.group(0) if section else ""
            for case in cases:
                sibling = case.get("intended_sibling")
                if sibling and sibling != row["slug"] and f"`{sibling}`" not in listed:
                    missing.append(f"{row['slug']} -> {sibling}")
        self.assertEqual(sorted(set(missing)), [])


if __name__ == "__main__":
    unittest.main()

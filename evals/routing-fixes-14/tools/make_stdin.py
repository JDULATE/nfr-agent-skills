"""Rebuild the router stdin used in routing-fixes-14.

Usage: python make_stdin.py <repo> <catalog.md> <prompts.json> <out.txt>
The prompts file must already hold only id and prompt fields (held_out removed).
The prefix is router_instruction_prefix from evals/routing-run.json. The file
delimiters below are this run's choice: the original run did not record its
layout, so they may differ from the historical stdin bytes.
"""
import json, sys
repo, catalog, prompts, out = sys.argv[1:5]
prefix = json.load(open(repo + "/evals/routing-run.json", encoding="utf-8-sig"))["router_instruction_prefix"]
text = (prefix + "\n===== routing-catalog.md =====\n" + open(catalog, encoding="utf-8", newline="").read()
        + "\n===== routing-prompts.json =====\n" + open(prompts, encoding="utf-8", newline="").read())
open(out, "w", encoding="utf-8", newline="").write(text)

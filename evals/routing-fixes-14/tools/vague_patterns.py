"""Classify vague-prompt misses (key expects "ask", router chose a skill).

Usage: python vague_patterns.py <repo> <run.json> [<run.json> ...]
Compares the given runs with the stored historical run
(evals/results/routing-results.json). Features: word count, first word, and a
lexical echo flag. The flag is set when the prompt shares a 5-letter stem with
the chosen slug, or when the chosen slug is in a small fixed synonym map.
"""
import collections, json, re, sys

repo, run_files = sys.argv[1], sys.argv[2:]
key = {r["id"]: r for r in json.load(open(repo + "/evals/routing-key.json", encoding="utf-8-sig"))}
prompts = {r["id"]: r["prompt"] for r in json.load(open(repo + "/evals/routing-prompts.json", encoding="utf-8-sig"))}
hist = {r["id"]: r["choice"] for r in json.load(open(repo + "/evals/results/routing-results.json", encoding="utf-8-sig"))}
runs = [{r["id"]: r["choice"] for r in json.load(open(f, encoding="utf-8-sig"))} for f in run_files]
SYN = {"faster": "performance", "slower": "performance", "reliable": "reliability", "rely": "dependability",
       "proven": "maturity", "valid": "conformance", "rules": "conformance", "plugins": "extensibility",
       "traffic": "scalability", "users": "scalability", "outage": "fault", "broke": "analyzability"}

def echo(prompt, slug):
    if not slug or slug == "ask":
        return False
    words = re.findall(r"[a-z]+", prompt.lower())
    stems = {w[:5] for w in words if len(w) >= 5}
    if any(part[:5] in stems for part in slug.split("-") if len(part) >= 5):
        return True
    return any(SYN.get(w, "~") in slug for w in words)

rows = []
for i, k in key.items():
    if k["group"] != "vague" or any(i not in r for r in runs):
        continue
    choices = [r.get(i) for r in runs]
    misses = sum(c != "ask" for c in choices)
    if misses == 0:
        continue
    routed = [c for c in choices if c and c != "ask"]
    top = collections.Counter(routed).most_common(1)[0][0] if routed else None
    p = prompts[i]
    rows.append({"id": i, "misses": misses, "of": len(runs), "historical": hist.get(i, "<not in historical set>"),
                 "choices": choices, "top": top, "words": len(p.split()), "first": p.split()[0].strip(".,?").lower(),
                 "echo": echo(p, top), "prompt": p})
rows.sort(key=lambda r: (-r["misses"], r["words"]))
vague = [i for i in key if key[i]["group"] == "vague" and all(i in r for r in runs)]
print(f"vague prompts: {len(vague)}; missed in >=1 run: {len(rows)}; "
      f"missed in all {len(runs)} runs: {sum(r['misses'] == len(runs) for r in rows)}")
newly = [r for r in rows if r["misses"] == len(runs) and r["historical"] == "ask"]
print(f"missed in every run but answered 'ask' historically: {len(newly)}")
lens_all = [len(prompts[i].split()) for i in vague]
print(f"mean words: all vague {sum(lens_all)/len(lens_all):.1f}; always-missed "
      f"{sum(r['words'] for r in rows if r['misses']==len(runs))/max(1,sum(r['misses']==len(runs) for r in rows)):.1f}")
always = [r for r in rows if r["misses"] == len(runs)]
print(f"always-missed with lexical echo of the chosen slug: {sum(r['echo'] for r in always)}/{len(always)}")
print("first word among always-missed:", collections.Counter(r["first"] for r in always).most_common(10))
print("first word among all vague prompts:", collections.Counter(prompts[i].split()[0].strip('.,?').lower() for i in vague).most_common(10))
by_first = collections.defaultdict(lambda: [0, 0])
for i in vague:
    f = prompts[i].split()[0].strip(".,?").lower()
    by_first[f][1] += 1
    by_first[f][0] += all(r.get(i) not in (None, "ask") for r in runs)
print("always-missed rate by first word (n>=5):",
      {f: f"{m}/{n}" for f, (m, n) in sorted(by_first.items(), key=lambda x: -x[1][1]) if n >= 5})
print("\nid | misses | historical | top choice | echo | words | prompt")
for r in rows:
    print(f"{r['id']} | {r['misses']}/{r['of']} | {r['historical']} | {r['top']} | {'yes' if r['echo'] else 'no'} | {r['words']} | {r['prompt']}")

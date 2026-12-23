"""Paired comparison (usage: python paired.py <repo> <run-a.json> <run-b.json>). of two blinded runs against evals/routing-key.json."""
import json, sys, glob, os
repo, head_f, after_f = sys.argv[1:4]
key = {r["id"]: r for r in json.load(open(repo + "/evals/routing-key.json", encoding="utf-8-sig"))}
prompts = {r["id"]: r["prompt"] for r in json.load(open(repo + "/evals/routing-prompts.json", encoding="utf-8-sig"))}
load = lambda f: {r["id"]: r["choice"] for r in json.load(open(f, encoding="utf-8-sig"))}
H, A = load(head_f), load(after_f)
exp = lambda i: key[i]["expected"] if isinstance(key[i]["expected"], list) else [key[i]["expected"]]
targets = {  # the 14 route NEAR-MISS case prompts
 "008-agility:near_miss[4]","013-auditability:near_miss[3]","014-augmentability:near_miss[3]","014-augmentability:near_miss[4]",
 "017-changeability:near_miss[4]","046-extendability:near_miss[3]","048-fault-failure-tolerance:near_miss[3]","061-likeability:near_miss[3]",
 "073-portability:near_miss[3]","085-reusability:near_miss[4]","088-scalability:near_miss[4]","094-structuredness:near_miss[4]",
 "095-suitability:near_miss[4]","102-traceability:near_miss[4]"}
src = {}
for f in glob.glob(repo + "/evals/[0-9][0-9][0-9]-*.json"):
    d = json.load(open(f, encoding="utf-8")); name = os.path.basename(f)[:-5]
    for kind in ("should_trigger", "near_miss"):
        for n, c in enumerate(d[kind], 1):
            src.setdefault(" ".join(c["prompt"].split()).lower(), []).append(f"{name}:{kind}[{n}]")
tally = {}
for i in key:
    g = key[i]["group"]; ho = key[i].get("held_out", False)
    for bucket in (g, "held_out" if ho else "rest", "all"):
        t = tally.setdefault(bucket, [0, 0, 0]); t[0] += H.get(i) in exp(i); t[1] += A.get(i) in exp(i); t[2] += 1
print("bucket      head   after  total")
for b, (h, a, n) in tally.items(): print(f"{b:10} {h:5} {a:6} {n:6}")
changed = [i for i in key if H.get(i) != A.get(i)]
print(f"\nchoices differing between runs: {len(changed)}")
for i in changed:
    hc, ac = H.get(i) in exp(i), A.get(i) in exp(i)
    tag = "FIXED" if ac and not hc else "REGRESSED" if hc and not ac else "both-wrong" if not ac else "both-ok"
    cases = src.get(" ".join(prompts[i].split()).lower(), [])
    t = "  <-TARGET" if any(c in targets for c in cases) else ""
    print(f"{tag:10} [{key[i]['group']}] {i} head={H.get(i)} after={A.get(i)} expected={exp(i)}{t}\n           {prompts[i]}\n           {'; '.join(cases)}")
print("\nTarget case prompts:")
for i in key:
    cases = src.get(" ".join(prompts[i].split()).lower(), [])
    if any(c in targets for c in cases):
        print(f"  [{key[i]['group']}] head={H.get(i)} after={A.get(i)} expected={exp(i)} :: {[c for c in cases if c in targets]}")

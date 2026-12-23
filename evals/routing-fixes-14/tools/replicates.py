"""Replicate analysis. Usage: python replicates.py <repo> <this-folder>."""
import json, sys, itertools
repo, base = sys.argv[1], sys.argv[2]
key = {r["id"]: r for r in json.load(open(repo + "/evals/routing-key.json", encoding="utf-8-sig"))}
prompts = {r["id"]: r["prompt"] for r in json.load(open(repo + "/evals/routing-prompts.json", encoding="utf-8-sig"))}
exp = lambda i: key[i]["expected"] if isinstance(key[i]["expected"], list) else [key[i]["expected"]]
touched = {"accountability","attractiveness","effectiveness","enhanceability","extensibility","installability",
           "modifiability","performance-efficiency-time-or-space-bounds","recoverability","uniformity"}
arms = {"head": ["head","head2","head3"], "after": ["after","after2","after3"]}
runs = {}
for arm, names in arms.items():
    for n in names:
        rows = json.load(open(f"{base}/run-{n}/router-response.json", encoding="utf-8-sig"))
        runs[n] = {r["id"]: r["choice"] for r in rows if r["id"] in key}
        bad = [r["id"] for r in rows if r["id"] not in key]
        if bad or len(runs[n]) != len(key): print(f"{n}: invalid ids {bad}, answered {len(runs[n])}/{len(key)}")
print("run      explicit  vague  user_voice  held_out  | vague->touched-skill")
for n, ch in runs.items():
    acc = {g: sum(ch.get(i) in exp(i) for i in key if key[i]["group"] == g) for g in ("explicit","vague","user_voice")}
    ho = sum(ch.get(i) in exp(i) for i in key if key[i].get("held_out"))
    vt = sum(ch.get(i) in touched for i in key if key[i]["group"] == "vague")
    print(f"{n:8} {acc['explicit']:4}/248 {acc['vague']:4}/242 {acc['user_voice']:4}/20 {ho:6}/12   | {vt}")
def diff(a, b): return sum(runs[a].get(i) != runs[b].get(i) for i in key)
print("\nwithin-arm disagreements (noise):", {f"{a}~{b}": diff(a,b) for arm in arms.values() for a,b in itertools.combinations(arm,2)})
print("cross-arm disagreements:", {f"{a}~{b}": diff(a,b) for a in arms["head"] for b in arms["after"]})
# explicit cases: any run in after wrong where all head runs right
print("\nexplicit cases correct in all head runs but wrong in some after run:")
for i in key:
    if key[i]["group"] != "explicit": continue
    h = [runs[n].get(i) in exp(i) for n in arms["head"]]; a = [runs[n].get(i) for n in arms["after"]]
    if all(h) and any(c not in exp(i) for c in a): print(f"  {i} after={a} expected={exp(i)} :: {prompts[i]}")
print("explicit cases wrong in some head run but correct in all after runs:")
for i in key:
    if key[i]["group"] != "explicit": continue
    h = [runs[n].get(i) for n in arms["head"]]; a = [runs[n].get(i) in exp(i) for n in arms["after"]]
    if all(a) and any(c not in exp(i) for c in h): print(f"  {i} head={h} expected={exp(i)} :: {prompts[i]}")
print("\nvague prompts routed to a touched skill: count of runs per arm (head/after), where they differ")
for i in key:
    if key[i]["group"] != "vague": continue
    h = sum(runs[n].get(i) in touched for n in arms["head"]); a = sum(runs[n].get(i) in touched for n in arms["after"])
    if h != a: print(f"  {h}/3 -> {a}/3  {[runs[n].get(i) for n in arms['after']]}  :: {prompts[i]}")

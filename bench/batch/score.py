"""Score the one-call test. Usage: python3 score.py [round-1.json]"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f"{HERE}/round-1.json")); d = d.get("result", d)
ARMS = ["ask8", "skill8", "separate"]; by = {m["id"]: m for m in d["made"]}; T = {a: [] for a in ARMS}; W = {a: [] for a in ARMS}; Q = {k: {a: [] for a in ARMS} for k in ("strong", "fresh")}
for b in range(3):
    ids = {i for i in by if by[i]["brief"] == b}; t = {a: [] for a in ARMS}; w = {a: [] for a in ARMS}; n = 0; fails = 0
    for j in d["judged"]:
        if not j or j["brief"] != b: continue
        if j["kind"] == "sort" and j.get("groups"):
            g = {}
            for k, x in enumerate(j["groups"]):
                for i in x["ids"]: g.setdefault(i, k)
            if set(g) != ids: print("  judge", j["judge"], "left out or invented", set(g) ^ ids)
            bad = {x["id"] for x in j["fails"]}; fails += len(bad); n += 1
            for a in ARMS:
                own = [i for i in ids if by[i]["arm"] == a and i in g and i not in bad]; t[a].append(len({g[i] for i in own}))
                w[a].append(np.mean([len({g[i] for i in own if by[i].get("call", 0) == c}) for c in sorted({by[i].get("call", 0) for i in own})]))
        elif j["kind"] == "rate" and j.get("ratings"):
            r = {x["id"]: x for x in j["ratings"]}
            for k in Q:
                for a in ARMS: Q[k][a].append(np.mean([r[i][k] for i in ids if by[i]["arm"] == a and i in r]))
    for a in ARMS: T[a].append(np.mean(t[a])); W[a].append(np.mean(w[a]))
    print("brief", b, "judges", n, "distinct per arm", t, "fails", fails)
print("distinct ideas: all of an arm's ideas (24, 24, 8); within eight")
for a in ARMS: print(f"{a:9} all {np.mean(T[a]):.2f} {np.round(T[a],1)}  within eight {np.mean(W[a]):.2f} {np.round(W[a],1)}  strong {np.mean(Q['strong'][a]):.2f}  fresh {np.mean(Q['fresh'][a]):.2f}")
x = np.array(T["skill8"]) - T["ask8"]; q = np.mean(Q["strong"]["skill8"]) - np.mean(Q["strong"]["ask8"])
print("skill8 - ask8", np.round(x, 2), "mean", round(x.mean(), 2), "strong", round(q, 2), "->", "skill8 wins" if x.mean() >= 3 and (x > 0).all() and q >= -.5 else "ask8 wins" if x.mean() <= -3 and (x < 0).all() and q <= .5 else "tie")

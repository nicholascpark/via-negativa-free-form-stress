"""Score the version three test. Usage: python3 score.py [round-1.json]"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f"{HERE}/round-1.json")); d = d.get("result", d)
ARMS = ["old", "big", "staged", "nochance"]; by = {m["id"]: m for m in d["made"]}; rng = np.random.default_rng(1)
count = {a: [] for a in ARMS}; raw = {a: [] for a in ARMS}; rate = {k: {a: [] for a in ARMS} for k in ("strong", "fresh")}; per = {}
for b in range(3):
    ids = [i for i in by if by[i]["brief"] == b]; c = {a: [] for a in ARMS}; u = {a: [] for a in ARMS}; fails = {a: [] for a in ARMS}; seen = {i: [] for i in ids}
    for j in (j for j in d["judged"] if j["brief"] == b):
        if j["kind"] == "sort":
            g = {}
            for k, x in enumerate(j["groups"]):
                for i in x["ids"]: g.setdefault(i, k)
            assert set(g) == set(ids), set(ids) ^ set(g)
            bad = {x["id"] for x in j["fails"]}
            for a in ARMS:
                mine = [i for i in ids if by[i]["arm"] == a]
                c[a].append(len({g[i] for i in mine if i not in bad})); u[a].append(len({g[i] for i in mine})); fails[a].append(sum(i in bad for i in mine))
        else:
            r = {x["id"]: x for x in j["ratings"]}; assert set(r) == set(ids), set(ids) ^ set(r)
            for i in ids: seen[i].append((r[i]["strong"], r[i]["fresh"]))
    per[b] = {i: np.mean(v, axis=0) for i, v in seen.items()}
    for a in ARMS:
        count[a].append(np.mean(c[a])); raw[a].append(np.mean(u[a]))
        for n, k in enumerate(("strong", "fresh")): rate[k][a].append(np.mean([per[b][i][n] for i in ids if by[i]["arm"] == a]))
    print("brief", b, "usable ideas", c, "fails", fails)
for a in ARMS: print(f"{a:9} usable {np.mean(count[a]):.2f} {np.round(count[a],1)}  all {np.mean(raw[a]):.2f}  strong {np.mean(rate['strong'][a]):.2f} {np.round(rate['strong'][a],1)}  fresh {np.mean(rate['fresh'][a]):.2f} {np.round(rate['fresh'][a],1)}")


def p(a, b, n, reps=20000):
    """Shuffle test inside each brief on one rating."""
    obs, null = 0, np.zeros(reps)
    for s in per.values():
        x = [v[n] for i, v in s.items() if by[i]["arm"] == a]; y = [v[n] for i, v in s.items() if by[i]["arm"] == b]
        obs += (np.mean(x) - np.mean(y)) / 3; z = rng.permuted(np.tile(np.r_[x, y], (reps, 1)), axis=1); null += (z[:, :len(x)].mean(1) - z[:, len(x):].mean(1)) / 3
    return round(float(obs), 2), round(float(np.mean(np.abs(null) >= abs(obs) - 1e-9)), 4)


lead = lambda a, b: np.array(count[a]) - count[b]
for a, b in (("staged", "old"), ("big", "old"), ("staged", "nochance"), ("staged", "big")): print(a, "-", b, "ideas", np.round(lead(a, b), 2), "mean", round(lead(a, b).mean(), 2), " strong", p(a, b, 0), " fresh", p(a, b, 1))
S = np.mean(rate["strong"]["staged"]) - np.mean(rate["strong"]["old"]); F = np.mean(rate["fresh"]["staged"]) - np.mean(rate["fresh"]["nochance"]); x = lead("staged", "old")
print("2.0 passes:", bool(x.mean() >= 1.2 - 1e-9 and (x > 0).all() and S >= -.5))
print("the pool was too small:", bool(lead("big", "old").mean() >= 1.2 - 1e-9))
print("chance matters:", bool(lead("staged", "nochance").mean() >= 1.2 - 1e-9 or F >= 1))

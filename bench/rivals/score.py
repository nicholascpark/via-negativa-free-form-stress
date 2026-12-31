"""Score the rival skills test. Usage: python3 score.py [round-1.json]"""
import itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f"{HERE}/round-1.json")); d = d.get("result", d)
ARMS = ["vn", "anti", "hermes", "vs"]; by = {m["id"]: m for m in d["made"]}; rng = np.random.default_rng(1)
count = {a: [] for a in ARMS}; strong = {a: [] for a in ARMS}; fresh = {a: [] for a in ARMS}; sim = {}
for b in range(3):
    ids = [i for i in by if by[i]["brief"] == b]; S = np.zeros((len(ids),) * 2); c = {a: [] for a in ARMS}; fails = {a: [] for a in ARMS}
    for j in d["judged"]:
        if j["brief"] != b: continue
        if j["kind"] == "sort":
            g = {}
            for k, x in enumerate(j["groups"]):
                for i in x["ids"]: g.setdefault(i, k)
            assert set(g) == set(ids), set(ids) ^ set(g)
            bad = {x["id"] for x in j["fails"]}; S += np.array([[g[x] == g[y] for y in ids] for x in ids], float) / 3
            for a in ARMS: c[a].append(len({g[i] for i in ids if by[i]["arm"] == a and i not in bad})); fails[a].append(sum(by[i]["arm"] == a for i in bad))
        else:
            r = {x["id"]: x for x in j["ratings"]}; assert set(r) == set(ids), set(ids) ^ set(r)
            for a in ARMS:
                strong[a].append(np.mean([r[i]["strong"] for i in ids if by[i]["arm"] == a])); fresh[a].append(np.mean([r[i]["fresh"] for i in ids if by[i]["arm"] == a]))
    np.fill_diagonal(S, 0); sim[b] = (ids, S)
    for a in ARMS: count[a].append(np.mean(c[a]))
    print("brief", b, "ideas", c, "fails", fails)
def p(a, b, n=20000):
    obs, null = 0, np.zeros(n)
    for ids, S in sim.values():
        k = [i for i, x in enumerate(ids) if by[x]["arm"] in (a, b)]; M = S[np.ix_(k, k)]; z = np.array([by[ids[i]]["arm"] == a for i in k])
        f = lambda z: (M[np.ix_(~z, ~z)].sum() - M[np.ix_(z, z)].sum()) / 2
        obs += f(z); null += [f(rng.permutation(z)) for _ in range(n)]
    return round(float(obs), 2), round(float(np.mean(np.abs(null) >= abs(obs) - 1e-9)), 3)
for a in ARMS: print(f"{a:7} ideas {np.mean(count[a]):.2f} {np.round(count[a],1)}  strong {np.mean(strong[a]):.2f}  fresh {np.mean(fresh[a]):.2f}")
for a in ARMS[1:]:
    diff = np.array(count["vn"]) - count[a]; q = np.mean(strong["vn"]) - np.mean(strong[a])
    w = "vn beats it" if diff.mean() >= 1.6 and (diff > 0).all() and q >= -.5 else "it beats vn" if diff.mean() <= -1.6 and (diff < 0).all() and q <= .5 else "tie"
    print("vn -", a, np.round(diff, 2), "mean", round(diff.mean(), 2), "strong", round(q, 2), "->", w, " repeated pairs saved, p:", p("vn", a))
print("ratings, vn minus rival, by brief, with a shuffle test")
for key in ("fresh", "strong"):
    m = {i: np.mean([next(x[key] for x in j["ratings"] if x["id"] == i) for j in d["judged"] if j["kind"] == "rate" and j["brief"] == by[i]["brief"]]) for i in by}
    for a in ARMS[1:]:
        G = [(np.array([m[i] for i in by if by[i]["brief"] == b and by[i]["arm"] == "vn"]), np.array([m[i] for i in by if by[i]["brief"] == b and by[i]["arm"] == a])) for b in range(3)]
        obs = [x.mean() - y.mean() for x, y in G]; null = np.zeros(20000)
        for x, y in G:
            z = rng.permuted(np.tile(np.r_[x, y], (20000, 1)), axis=1); null += (z[:, :len(x)].mean(1) - z[:, len(x):].mean(1)) / 3
        print(" ", key, a, np.round(obs, 2), "mean", round(np.mean(obs), 2), "p", round(float(np.mean(np.abs(null) >= abs(np.mean(obs)) - 1e-9)), 4))

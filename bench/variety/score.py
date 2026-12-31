"""Score the variety rounds. Usage: python3 score.py [round-2.json] [round-1.json]"""
import collections, itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ARMS = ["dice", "own", "plain"]
def load(f):
    d = json.load(open(f)); d = d.get("result", d); out = []
    for b in sorted({m.get("brief", 0) for m in d["made"]}):
        arm = {m["id"]: m["arm"] for m in d["made"] if m.get("brief", 0) == b}
        js = []
        for j in d["judged"]:
            if j.get("brief", 0) != b: continue
            g = {}
            for k, x in enumerate(j["groups"]):
                for i in x["ids"]: g.setdefault(i, k)
            assert set(g) == set(arm), (b, set(arm) ^ set(g))
            js.append((g, {x["id"] for x in j["fails"]}, j))
        out.append((arm, js))
    return out
def distinct(arm, js, a): return [len({g[i] for i in arm if arm[i] == a and i not in bad}) for g, bad, _ in js]
def pairs(arm, js):
    ids = list(arm); S = sum(np.array([[g[x] == g[y] for y in ids] for x in ids], float) for g, _, _ in js) / len(js); np.fill_diagonal(S, 0); return ids, S
def shuffle_test(briefs, a, b, n=20000):
    rng = np.random.default_rng(1); obs = 0; null = np.zeros(n)
    for arm, js in briefs:
        ids, S = pairs(arm, js); k = [i for i, x in enumerate(ids) if arm[x] in (a, b)]; S = S[np.ix_(k, k)]; z = np.array([arm[ids[i]] == a for i in k])
        f = lambda z: (S[np.ix_(~z, ~z)].sum() - S[np.ix_(z, z)].sum()) / 2
        obs += f(z); null += [f(rng.permutation(z)) for _ in range(n)]
    return round(float(obs), 2), round(float(np.mean(np.abs(null) >= abs(obs) - 1e-9)), 4)
def report(name, briefs):
    print("==", name); m = {a: [np.mean(distinct(arm, js, a)) for arm, js in briefs] for a in ARMS}
    for i, (arm, js) in enumerate(briefs): print(" brief", i, {a: distinct(arm, js, a) for a in ARMS}, "fails", {a: [sum(arm[x] == a for x in bad) for _, bad, _ in js] for a in ARMS})
    print(" mean", {a: round(float(np.mean(v)), 2) for a, v in m.items()})
    for a, b in (("dice", "plain"), ("dice", "own"), ("own", "plain")): print(" ", a, "-", b, "per brief", [round(float(x - y), 2) for x, y in zip(m[a], m[b])], "fewer repeated pairs, p:", shuffle_test(briefs, a, b))
if __name__ == "__main__":
    f = sys.argv[1:] or [f"{HERE}/round-2.json", f"{HERE}/round-1.json"]
    r = [load(x) for x in f]
    for x, y in zip(f, r): report(os.path.basename(x), y)
    if len(r) > 1: report("all briefs together", [b for x in r for b in x])

"""Count the blind votes in the mid-task test."""
import collections, json, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "round-1.json")))
T = collections.defaultdict(lambda: [0, 0, 0])
for v in d["verdicts"]:
    arm = {"X": v["first"], "Y": "plain" if v["first"] == "skill" else "skill"}
    T[v["job"]][0] += arm[v["stronger"]] == "skill"; T[v["job"]][1] += arm[v["less_predictable"]] == "skill"; T[v["job"]][2] += 1
for k, (s, l, n) in T.items(): print(f"{k:7} skill stronger {s}/{n}  skill less predictable {l}/{n}")
won = sum(s > n / 2 for s, _, n in T.values()); lost = sum(s < n / 2 for s, _, n in T.values())
print("helps" if won >= 3 else "does harm" if lost >= 3 else "no clear difference")

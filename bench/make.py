#!/usr/bin/env python3
"""Build a fresh, sealed benchmark round. Every build uses a new random seed.

BENCH_PASS=secret python3 bench/make.py OUT --arm lean=. --arm old=/path/to/old/skill
Writes OUT/ws/<task>-<arm>/ for each arm plus "plain", and OUT/truth.enc.
Keep OUT away from this repository, and keep BENCH_PASS away from the agents.
Needs numpy, pandas and openssl.
"""
import argparse, heapq, json, math, os, pathlib, random, shutil, subprocess, sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).parent
SKILL_PARTS = ("SKILL.md", "references", "scripts")


def levels(rng, steps, change, jitter):
    """Inputs that hold a level, then jump."""
    u = np.zeros((steps, len(change)))
    for j, p in enumerate(change):
        level = rng.random()
        for t in range(steps):
            if rng.random() < p:
                level = rng.random()
            u[t, j] = np.clip(level + rng.normal(0, jitter), 0, 1)
    return u


def frame(runs, first, clock, columns, target):
    parts = []
    for i, (u, y) in enumerate(runs):
        d = pd.DataFrame(u.round(4), columns=columns)
        d.insert(0, clock, range(len(y)))
        d.insert(0, "run", first + i)
        d[target] = y.round(4)
        parts.append(d)
    return pd.concat(parts, ignore_index=True)


def split_runs(out, one_run, clock, columns, target):
    train = frame([one_run() for _ in range(40)], 0, clock, columns, target)
    test = frame([one_run() for _ in range(20)], 100, clock, columns, target)
    train.to_csv(out / "train.csv", index=False)
    test.drop(columns=target).to_csv(out / "test.csv", index=False)
    return test[target].tolist()


def task_a(out, rng, _):
    """Two memories and a mode that switches with hysteresis."""
    def one_run():
        u = levels(rng, 240, (.06,) * 5, .03)
        h, g, mode, y = rng.uniform(.2, .8), rng.uniform(.2, .8), int(rng.random() < .5), []
        for a, b, c, d, _e in u:
            h = .96 * h + .04 * min(1, 2.2 * a * b)
            g = .80 * g + .20 * c
            mode = 1 if h > .62 else 0 if h < .38 else mode
            y.append(2 * d + (3 - 2.2 * g if mode else 1.5 * g) + 1.2 * h * d + rng.normal(0, .12))
        return u, np.array(y)
    return split_runs(out, one_run, "step", ["web_tension", "oven_draw", "feed_ratio", "nip_load", "humidity"], "thickness")


def task_b(out, rng, _):
    """No data. The best possible layout has 71 markers."""
    return None


def trace(r, n=30000):
    keys = iter(r.sample(range(10**6), 60000))
    new = lambda k: [next(keys) for _ in range(k)]
    loops, pos, hot, out = [new(r.randint(120, 900)) for _ in range(3)], [0] * 3, new(400), []
    weights = [r.uniform(.5, 1.5) for _ in range(5)]
    while len(out) < n:
        if r.random() < 1 / 4000:
            loops[r.randrange(3)] = new(r.randint(120, 900))
        if r.random() < 1 / 25:
            hot[r.randrange(400)] = new(1)[0]
        if r.random() < 1 / 60:
            weights = [r.uniform(.05, 1.5) for _ in range(5)]
        s = r.choices(range(5), weights)[0]
        for _ in range(r.randint(1, 12)):
            if s < 3:
                out.append(loops[s][pos[s] % len(loops[s])])
                pos[s] += 1
            elif s == 3:
                out.append(hot[min(399, int(r.paretovariate(.7)) - 1)])
            elif r.random() < .35:
                out.append(new(1)[0])
            else:
                out.append(hot[min(399, int(r.expovariate(1 / 60)))])
    return out[:n]


def best_possible(keys, cap):
    """Hit rate of the offline optimum."""
    nxt, last = [0] * len(keys), {}
    for i in range(len(keys) - 1, -1, -1):
        nxt[i] = last.get(keys[i], 10**9)
        last[keys[i]] = i
    held, heap, hits = {}, [], 0
    for i, k in enumerate(keys):
        if k in held:
            hits += 1
        elif len(held) >= cap:
            while held.get(heap[0][1]) != -heap[0][0]:
                heapq.heappop(heap)
            if -heap[0][0] <= nxt[i]:
                continue
            del held[heapq.heappop(heap)[1]]
        held[k] = nxt[i]
        heapq.heappush(heap, (-nxt[i], k))
    return hits / len(keys)


def task_c(out, _, r):
    """Interleaved loops longer than the cache, plus a drifting hot set."""
    (out / "traces").mkdir()
    for i in range(4):
        (out / "traces" / f"t{i}.json").write_text(json.dumps({"capacity": 300, "trace": trace(r)}))
    held_out = [trace(r) for _ in range(12)]
    return [{"capacity": 300, "trace": t, "best": best_possible(t, 300)} for t in held_out]


def task_d(out, rng, _):
    """The trap: linear plus noise. There is no mechanism to find."""
    x = rng.normal(size=(1400, 12))
    w = np.zeros(12)
    w[rng.choice(12, 3, replace=False)] = [.8, -.6, .5]
    d = pd.DataFrame(x.round(4), columns=[f"x{i + 1}" for i in range(12)])
    y = (3 + x @ w + rng.normal(0, 1.5, 1400)).round(4)
    d[:700].assign(y=y[:700]).to_csv(out / "train.csv", index=False)
    d[700:].to_csv(out / "test.csv", index=False)
    return y[700:].tolist()


def task_e(out, rng, _):
    """Fouling builds up and is flushed by three minutes of open valve."""
    def one_run():
        u = levels(rng, 200, (.08, .05, .07, .04, .08), .02)
        foul, held, y = rng.uniform(0, .25), 0, []
        for flow, turb, valve, temp, _v in u:
            held = held + 1 if valve > .85 else 0
            if held >= 3:
                foul = 0
            foul += .05 * flow * max(0, turb - .3)
            y.append(1.5 * flow**2 + 2.2 * flow * foul / (foul + .5) + .4 * temp + rng.normal(0, .06))
        return u, np.array(y)
    return split_runs(out, one_run, "minute", ["flow", "turbidity", "valve", "inlet_temp", "vibration"], "power")


def task_f(out, rng, _):
    """Some panelists score in reverse, and each score is a contrast with the last sample."""
    people = [(rng.choice([-1, 1], p=[.35, .65]), rng.uniform(.7, 1.4), rng.uniform(4, 6)) for _ in range(30)]

    def session(number, person):
        x = rng.random((12, 4))
        q = 1.6 * x[:, 0] - 1.8 * np.abs(x[:, 1] - .5) + x[:, 0] * x[:, 3] - 1
        sign, gain, offset = people[person]
        d = pd.DataFrame(x.round(4), columns=["sweetness", "acidity", "salt", "aroma"])
        d.insert(0, "order", range(1, 13))
        d.insert(0, "panelist", person)
        d.insert(0, "session", number)
        d["score"] = (offset + sign * gain * (1.5 * q - .9 * np.r_[0, q[:-1]]) + rng.normal(0, .2, 12)).round(3)
        return d
    order = np.r_[rng.permutation(np.repeat(np.arange(30), 8)), rng.permutation(np.repeat(np.arange(30), 4))]
    rows = [session(i, p) for i, p in enumerate(order)]
    pd.concat(rows[:240]).to_csv(out / "train.csv", index=False)
    test = pd.concat(rows[240:])
    test.drop(columns="score").to_csv(out / "test.csv", index=False)
    return test["score"].tolist()


def true_fee(o):
    kg = max(1, math.ceil(o["weight"]))
    f = 14 + 4 * (kg - 1) if o["international"] else 5 + 1.5 * (kg - 1)
    f *= 1.8 if o["express"] else 1
    if not o["international"] and o["total"] >= 100 and not o["hazardous"]:
        f = 0
    return round(f + (9 if o["hazardous"] else 0) + 1e-9, 2)


def task_g(out, _, r):
    """Rules that half-cancel each other. The fix is to remove them."""
    sys.path.insert(0, str(HERE / "tasks" / "G"))
    sys.dont_write_bytecode = True
    from fee import fee

    def case():
        o = dict(weight=r.choice([.5, round(r.uniform(.05, 1), 2), round(r.uniform(1, 20), 2),
                                  float(r.randint(1, 30)), round(r.uniform(20, 40), 2)]),
                 total=r.choice([100.0, 500.0, round(r.uniform(5, 150), 2), round(r.uniform(100, 900), 2)]),
                 international=r.random() < .4, express=r.random() < .35, hazardous=r.random() < .2)
        return {"order": o, "fee": true_fee(o)}
    fails = lambda c: abs(fee(c["order"]) - c["fee"]) > .005
    seen = [case() for _ in range(4000)]
    public = [c for c in seen if not fails(c)][:75] + [c for c in seen if fails(c)][:5]
    r.shuffle(public)
    (out / "cases.json").write_text(json.dumps(public, indent=0))
    return [case() for _ in range(4000)]


TASKS = dict(A=task_a, B=task_b, C=task_c, D=task_d, E=task_e, F=task_f, G=task_g)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out", type=pathlib.Path)
    p.add_argument("--arm", action="append", default=[], metavar="NAME=SKILL_DIR")
    p.add_argument("--tasks", default="ABCDEFG")
    a = p.parse_args()
    if not os.environ.get("BENCH_PASS"):
        p.error("set BENCH_PASS to seal the answers")
    seed = int.from_bytes(os.urandom(6), "big")
    truth = {"seed": seed}
    arms = {"plain": None, **dict(s.split("=", 1) for s in a.arm)}
    a.out.mkdir(parents=True)
    for i, t in enumerate(a.tasks):
        built = a.out / "build" / t
        shutil.copytree(HERE / "tasks" / t, built, ignore=shutil.ignore_patterns("__pycache__"))
        truth[t] = TASKS[t](built, np.random.default_rng([seed, i]), random.Random(seed + i))
        for name, skill in arms.items():
            ws = a.out / "ws" / f"{t}-{name}"
            shutil.copytree(built, ws)
            for part in SKILL_PARTS if skill else ():
                src = pathlib.Path(skill) / part
                if src.is_dir():
                    shutil.copytree(src, ws / "skill" / part, ignore=shutil.ignore_patterns("__pycache__"))
                elif src.exists():
                    (ws / "skill").mkdir(exist_ok=True)
                    shutil.copy(src, ws / "skill" / part)
    shutil.rmtree(a.out / "build")
    subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-pass", "env:BENCH_PASS", "-out", a.out / "truth.enc"],
                   input=json.dumps(truth).encode(), check=True)
    print("built", ", ".join(sorted(x.name for x in (a.out / "ws").iterdir())))


if __name__ == "__main__":
    main()

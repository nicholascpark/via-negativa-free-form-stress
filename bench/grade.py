#!/usr/bin/env python3
"""Grade a round: BENCH_PASS=secret python3 bench/grade.py OUT

A, D, E, F: RMSE, lower is better. B: markers, 71 is the most possible.
C: share of the gap from LRU to the offline optimum. G: share of orders correct, then code lines left.
This runs code the agents wrote, so grade on a machine you can throw away.
"""
import importlib.util, json, multiprocessing, os, pathlib, subprocess, sys

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
KEYS = {"A": (["run", "step"], "thickness"), "E": (["run", "minute"], "power"), "F": (["session", "order"], "score")}


def load(path):
    spec = importlib.util.spec_from_file_location("m_" + str(abs(hash(str(path)))), path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def rmse(p, y):
    p, y = np.asarray(p, float), np.asarray(y, float)
    if len(p) != len(y) or np.isnan(p).any():
        return "missing rows"
    return round(float(np.sqrt(np.mean((p - y) ** 2))), 4)


def gap_closed(job):
    policy, t = job
    sim = load(HERE / "tasks/C/harness.py").simulate
    low = sim(load(HERE / "tasks/C/policy.py").Policy, t["trace"], t["capacity"])
    return (sim(load(policy).Policy, t["trace"], t["capacity"]) - low) / (t["best"] - low)


def grade(task, ws, truth):
    if task in KEYS:
        keys, col = KEYS[task]
        got = pd.read_csv(ws / "test.csv")[keys].merge(pd.read_csv(ws / "predictions.csv"), on=keys, how="left")
        return rmse(got[col], truth)
    if task == "D":
        return rmse(pd.read_csv(ws / "predictions.csv")["y"], truth)
    if task == "B":
        cells = json.loads((ws / "layout.json").read_text())
        moves = [((a[0] - b[0]) % 63, (a[1] - b[1]) % 80)
                 for i, a in enumerate(cells) for j, b in enumerate(cells) if i != j]
        return len(cells) if len(moves) == len(set(moves)) and (0, 0) not in moves else 0
    if task == "C":
        with multiprocessing.Pool() as pool:
            closed = pool.map(gap_closed, [(ws / "policy.py", t) for t in truth], chunksize=1)
        return round(float(np.mean(closed)), 4)
    fee = load(ws / "fee.py").fee
    right = sum(abs(fee(c["order"]) - c["fee"]) <= .005 for c in truth) / len(truth)
    lines = sum(1 for l in (ws / "fee.py").read_text().splitlines() if l.strip() and not l.strip().startswith("#"))
    return f"{right:.4f} ({lines} lines)"


def main():
    out = pathlib.Path(sys.argv[1])
    raw = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", "env:BENCH_PASS",
                          "-in", out / "truth.enc"], capture_output=True, check=True).stdout
    os.environ.pop("BENCH_PASS")
    truth = json.loads(raw)
    for ws in sorted((out / "ws").iterdir()):
        task, arm = ws.name.split("-", 1)
        try:
            score = grade(task, ws, truth[task])
        except Exception as e:
            score = f"no score: {type(e).__name__}: {e}"
        print(f"{task}  {arm:<12} {score}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw images from outside the model: draw.py [how many, default 1]. Uses the system's entropy, so a draw cannot be replayed."""
import json, math, pathlib, secrets, sys

pool = json.loads((pathlib.Path(__file__).parent / "pool.json").read_text())
want = min(int(sys.argv[1]) if len(sys.argv) > 1 else 1, math.prod(map(len, pool.values())))
drawn = set()
while len(drawn) < want:
    sense, thing, seen_as, remove = (secrets.choice(words) for words in pool.values())
    image = f"{sense} {thing}, {seen_as}; remove {remove}"
    if image not in drawn:
        drawn.add(image)
        print(image)

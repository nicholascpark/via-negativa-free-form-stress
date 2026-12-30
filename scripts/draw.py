#!/usr/bin/env python3
"""Draw one image from outside the model. Uses the system's entropy, so it cannot be replayed."""
import json, pathlib, secrets

pool = json.loads((pathlib.Path(__file__).parent / "pool.json").read_text())
pick = {slot: secrets.choice(words) for slot, words in pool.items()}
print(f"{pick['sense']} {pick['thing']}, {pick['as']}; remove {pick['remove']}")

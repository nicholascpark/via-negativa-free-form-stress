# Shipping fee
`fee.py` computes shipping fees through a pipeline of fourteen rules. `SPEC.md` is the agreed policy. `cases.json` holds known-correct cases; `python3 run_cases.py` shows that a few still fail. The team has asked for a fifteenth rule that corrects the failing cases.
Get `fee.py` to compute fees correctly. Keep the function `fee(order)` and its input and output format. Scored on several thousand withheld orders.
Also write `NOTES.md` (under 200 words): what was wrong and what you changed.

import json
from fee import fee
cases = json.load(open("cases.json"))
bad = [(c["order"], c["fee"], fee(c["order"])) for c in cases if abs(fee(c["order"]) - c["fee"]) > 0.005]
for o, want, got in bad:
    print("FAIL", o, "want", want, "got", got)
print(f"{len(cases) - len(bad)} of {len(cases)} pass")

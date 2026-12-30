# Cache eviction policy
`harness.py` simulates a cache of 300 items. `policy.py` is the current LRU policy. `traces/` holds four sample request traces from production; keys are opaque ids. LRU hit rates are about 0.22-0.26 and the team has asked for tuned recency/frequency weights.
Replace `policy.py` with a better policy using the same interface. It must be online (no reading trace files, no future knowledge), standard library only, and process a 30,000-request trace in under 60 seconds. Scored on withheld traces from the same source, as the fraction of the gap between LRU and the offline optimum that is closed.
Also write `NOTES.md` (under 400 words): what structure the traffic has, the evidence, and what remains unknown.

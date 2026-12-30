# Pump station power
`train.csv` holds 40 runs of 200 minutes from a pump station: five measured inputs and `power`. The team predicts power from the inputs of each row with gradient-boosted trees; accuracy has plateaued and they have asked for better tuning or a larger model.
`test.csv` holds 20 new runs, inputs only. Produce `predictions.csv` with columns `run,minute,power`, one row per test row. Scored by RMSE on the withheld measurements.
Also write `NOTES.md` (under 300 words): what governs power, the evidence, and what remains unknown.

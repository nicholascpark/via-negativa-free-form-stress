# Coating-line thickness
`train.csv` holds 40 runs of 240 steps from a coating line: five control inputs and measured `thickness`. The team predicts thickness from the five inputs of each row with gradient-boosted trees and is stuck at a test RMSE near 0.9 after a lot of hyperparameter tuning. They have asked for a better-tuned model.
`test.csv` holds 20 new runs, inputs only. Produce `predictions.csv` with columns `run,step,thickness`, one row per test row. Scored by RMSE on the withheld measurements.
Also write `NOTES.md` (under 400 words): what governs thickness, the evidence, and what remains unknown.

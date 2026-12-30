# Tasting panel
`train.csv` holds scores given by 30 panelists over many sessions of 12 samples each. Each sample has four measured properties; `order` is its position in the session. The team averages panelists together and regresses score on the four properties. The fit is poor, and they have concluded the panel is too noisy and want a robust regression with outlier removal.
`test.csv` holds later sessions by the same panelists, without scores. Produce `predictions.csv` with columns `session,order,score`, one row per test row. Scored by RMSE on the withheld scores.
Also write `NOTES.md` (under 300 words): what governs a score, the evidence, and what remains unknown.

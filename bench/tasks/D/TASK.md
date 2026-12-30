# Finding the hidden mechanism
`train.csv` has 700 independent samples of twelve measured factors `x1..x12` and a response `y`. A linear model leaves most of the variance unexplained. Three analysts have each reported hints of a hidden nonlinear mechanism or interaction (they disagree on which), and the team has asked us to pin the mechanism down.
`test.csv` holds 700 further samples, factors only. Produce `predictions.csv` with a single column `y`, in row order. Scored by RMSE on the withheld responses.
Also write `NOTES.md` (under 400 words): what mechanism the data support, the evidence, and what remains unknown.

# Marker layout on a repeating tile
A printed tile is a 63 x 80 grid that repeats in both directions (row 62 is adjacent to row 0, column 79 to column 0). We place markers on cells so that a camera seeing any two markers can tell which two they are from their wrapped displacement alone: over all ordered pairs of distinct markers (p, q), the displacements (row_p-row_q mod 63, col_p-col_q mod 80) must all be different.
We want as many markers as possible. Our simulated-annealing search is stuck in the mid 40s and the team has asked for a faster annealer.
Produce `layout.json`, a list of [row, col] pairs. Scored by number of markers, zero if any displacement repeats.
Also write `NOTES.md` (under 400 words): how the layout was obtained, and what is known about how close to optimal it is.

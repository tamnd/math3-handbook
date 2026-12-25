"""P4, Chapter 4, fig:mixt-hypercube. The coordinates of the lazy walk on {0, 1}^8, refreshed one by one.

Each step picks a coordinate and puts a fair bit there. The program finds the time when all have been picked.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, SEED = 8, 1
rng = np.random.default_rng(SEED)
state, seen, rows, picks = [0] * N, set(), [], []
rows.append((list(state), set()))
while len(seen) < N:
    i, bit = int(rng.integers(N)), int(rng.integers(2))
    state[i] = bit
    seen.add(i)
    picks.append(i)
    rows.append((list(state), set(seen)))
TAU = len(picks)
assert TAU == 20, TAU

ALT = ("A table with 8 rows, one for each coordinate, and one column for each time from 0 to 20. Each cell "
       "holds the bit at that time. A cell is shaded from the first time its coordinate is picked. The picked "
       "coordinate of each step has a dark frame. At time 20 the last coordinate is picked, and the whole column is "
       "shaded.")


@figure("p4-mixt-hypercube", size=(FULL, 2.1), aspect="equal", alt=ALT)
def cube(c):
    for t, (s, done) in enumerate(rows):
        for i in range(N):
            x, y = t, N - 1 - i
            sq = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
            if i in done:
                c.region(sq, color="series1", k=0.85)
            c.path(sq, color="light", width=0.4, closed=True)
            c.label((x + 0.5, y + 0.5), str(s[i]), pos="center", size="scriptsize")
    for t, i in enumerate(picks, 1):
        y = N - 1 - i
        c.path([(t, y), (t + 1, y), (t + 1, y + 1), (t, y + 1)], color="ink", width=1.0, closed=True)
    for t in (0, 5, 10, 15, TAU):
        c.label((t + 0.5, 0), str(t), pos="below", size="footnotesize")
    c.label((-0.1, N / 2), r"i", pos="left", size="footnotesize")
    c.label((TAU + 1.1, 0), r"t", pos="below right", size="footnotesize")

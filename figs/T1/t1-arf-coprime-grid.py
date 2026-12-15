"""T1, Chapter 5, fig:arf-coprime-grid. The coprime pairs in a 40 by 40 grid.

A dot marks each (a, b) with 1 <= a, b <= 40 and gcd(a, b) = 1. There are 979 of the 1600 points, 61.2 percent,
close to 6/pi^2 = 60.8 percent. The empty lines are the rows and columns of a with many small prime factors, and the
diagonal a = b is empty except at (1, 1). The program counts the dots and checks 979 = 2 * (phi(1) + ... + phi(40)) - 1.
"""

import math

from mhb.figlib import figure

N = 40
PTS = [(a, b) for a in range(1, N + 1) for b in range(1, N + 1) if math.gcd(a, b) == 1]
PHI = [sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1) for n in range(1, N + 1)]
assert len(PTS) == 979 == 2 * sum(PHI) - 1

ALT = ("A square grid of 40 by 40 positions with a dot at each coprime pair (a, b). About 61 percent of the "
       "positions have a dot. Rows and columns at even numbers are half empty, the diagonal is empty except at "
       "(1, 1), and the rows of 30 and 36 are sparse.")


@figure("t1-arf-coprime-grid", size=(2.8, 2.8), alt=ALT)
def grid(c):
    for a, b in PTS:
        c.point((a, b), color="series1", r=0.9)
    c.polygon([(0.4, 0.4), (N + 0.6, 0.4), (N + 0.6, N + 0.6), (0.4, N + 0.6)], color="light", width=0.4)
    for t in (1, 10, 20, 30, 40):
        c.label((t, 0.4), str(t), pos="below", size="scriptsize", color="muted")
        c.label((0.4, t), str(t), pos="left", size="scriptsize", color="muted")

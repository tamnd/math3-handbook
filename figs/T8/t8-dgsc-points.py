"""T8, Chapter 5, fig:dgsc-points. The 16 points s + t sqrt(2) with 0 <= s, t <= 3, in rows by t and together on one line.

The program checks that the 16 points are distinct and finds the smallest gap.
"""

from math import sqrt

from mhb.figlib import figure

R = sqrt(2)
P = {(s, t): s + t * R for s in range(4) for t in range(4)}
V = sorted(P.values())
assert len(V) == 16 and round(min(b - a for a, b in zip(V, V[1:])), 4) == 0.1716
assert abs(V[-1] - (3 + 3 * R)) < 1e-12 and V[-1] < 7.3
COL = ("series1", "series2", "series3", "ink")

ALT = ("Four rows for t = 3, 2, 1, 0 with four points each. The row for t starts at t times the square root of 2, and the steps "
       "are 1. A number line from 0 to 7 below has all 16 points, and no two of them coincide.")


@figure("t8-dgsc-points", size=(5.2, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.0, 7.8, -1.75, 4.0)
    for t in range(4):
        y = 0.75 + 0.9 * t
        c.segment((-0.15, y), (7.45, y), color="muted", width=0.3)
        c.label((-0.3, y), f"t = {t}", pos="left", color=COL[t], size="footnotesize")
        for s in range(4):
            c.point((P[(s, t)], y), color=COL[t], r=2.2)
    c.arrow((-0.3, -0.6), (7.7, -0.6), width=0.8)
    for k in range(8):
        c.segment((k, -0.75), (k, -0.45), width=0.6)
        c.label((k, -0.75), str(k), pos="below", size="footnotesize")
    for (s, t), x in P.items():
        c.point((x, -0.6), color=COL[t], r=2.2)

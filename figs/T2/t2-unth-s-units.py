"""T2, Chapter 7, fig:unth-s-units. The positive S-units 2^a 3^b of Q for S = {2, 3} as a lattice in the plane.

The program checks that no drawn point other than the origin lies on the line a log 2 + b log 3 = 0, and that 8 and 9 are
the points (3, 0) and (0, 2).
"""

import math

from mhb.figlib import WIDE, figure

A, B = 5, 3
L2, L3 = math.log(2), math.log(3)
PTS = [(a, b) for a in range(-A, A + 1) for b in range(-B, B + 1)]
assert all(abs(a * L2 + b * L3) > 0.05 for a, b in PTS if (a, b) != (0, 0))
assert 2 ** 3 + 1 == 3 ** 2
ALT = ("A square grid of dots with the axes a and b. A line of negative slope passes through the origin and meets no other "
       "dot. Two dashed parallels pass near each other through the points 8 = (3, 0) and 9 = (0, 2).")


@figure("t2-unth-s-units", size=(WIDE * 0.94, 3.1), alt=ALT)
def plot(c):
    c.axes(-A - 0.4, A + 0.4, -B - 0.4, B + 0.4, xlabel="a", ylabel="b", xticks=(), yticks=(), over=0.3, zero="")
    X = A + 0.3
    c.segment((-X, X * L2 / L3), (X, -X * L2 / L3), color="accent", width=1.0)
    for v in (8, 9):
        lo, hi = -2.0, X
        c.segment((lo, (math.log(v) - lo * L2) / L3), (hi, (math.log(v) - hi * L2) / L3), color="muted", width=0.7,
                  dash="dashed")
    for p in PTS:
        c.point(p, color="ink", r=1.6)
    for p, w, pos in (((3, 0), "8", "below left"), ((0, 2), "9", "above right"), ((1, 0), "2", "below left"),
                      ((0, 1), "3", "below left"), ((0, 0), "1", "below left")):
        c.point(p, color="accent", r=2.2)
        c.label(p, w, pos=pos, size="footnotesize", gap=4)

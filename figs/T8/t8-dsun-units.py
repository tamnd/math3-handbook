"""T8, Chapter 10, fig:dsun-units. The logarithmic vectors of the units e1^a e2^b of the field of t^3 - 9t - 2.

The program computes the roots and the two vectors, and checks that they are the ones of the text.
"""

import math

from mhb.figlib import figure


def root(lo, hi):
    f = lambda t: t**3 - 9 * t - 2
    up = f(hi) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if (f(m) > 0) == up else (m, hi)
    return (lo + hi) / 2


TH = [root(-4, -2), root(-1, 0), root(2, 4)]
V1 = [math.log(abs(1 + 9 * t - 3 * t * t)) for t in TH]
V2 = [math.log(abs(1 + 4 * t - 2 * t * t)) for t in TH]
assert [round(v, 5) for v in V1] == [3.90915, 0.14925, -4.05840] and [round(v, 5) for v in V2] == [3.30101, -5.07021, 1.76919]
assert abs(sum(V1)) < 1e-9 and abs(sum(V2)) < 1e-9
PTS = {(a, b): (a * V1[0] + b * V2[0], a * V1[1] + b * V2[1]) for a in range(-3, 4) for b in range(-3, 4)}
X, Y = 23.0, 17.0
assert max(abs(p[0]) for p in PTS.values()) < X and max(abs(p[1]) for p in PTS.values()) < Y
# One coordinate negative and two positive; the third coordinate is -(x + y).
SECTORS = [("1", [(0, 0), (-Y, Y), (-X, Y), (-X, 0)], (-19.4, 5.2)), ("2", [(0, 0), (X, 0), (X, -Y), (Y, -Y)], (19.6, -8.2)),
           ("3", [(0, 0), (X, 0), (X, Y), (0, Y)], (19.6, 12.2))]
ALT = ("49 points of a lattice in a plane with the axes l_1 and l_2. The arrow v_1 goes from 0 to the right, almost along the axis, "
       "and v_2 goes to the right and down. Three sectors with their vertex at 0 are shaded: one at the upper right, one at the "
       "left above the axis, and one at the right below the axis. They are named by the small conjugate.")


@figure("t8-dsun-units", size=(4.6, 3.4), aspect="equal", alt=ALT)
def plot(c):
    c.view(-X - 0.5, X + 3.2, -Y - 0.5, Y + 2)
    for name, poly, at in SECTORS:
        c.region(poly, color="series1", k=0.86)
    c.arrow((-X, 0), (X + 1, 0), color="muted", width=0.5)
    c.arrow((0, -Y), (0, Y + 1), color="muted", width=0.5)
    c.label((X + 1, 0), r"l_1", pos="right", size="footnotesize")
    c.label((0, Y + 1), r"l_2", pos="left", size="footnotesize")
    for p in PTS.values():
        c.point(p, color="ink", r=1.4)
    c.arrow((0, 0), PTS[1, 0], color="series2", width=1.1)
    c.arrow((0, 0), PTS[0, 1], color="series2", width=1.1)
    c.label(PTS[1, 0], "v_1", pos="above", size="footnotesize")
    c.label(PTS[0, 1], "v_2", pos="below", size="footnotesize")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    for name, poly, at in SECTORS:
        c.label(at, rf"i_0 = {name}", pos="center", size="footnotesize", halo=True)

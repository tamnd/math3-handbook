"""G14, Chapter 7, fig:rrsf-six-points. Six points of the plane, a line through two and a conic through five of them."""

from fractions import Fraction as Q
from itertools import combinations

import numpy as np

from mhb.figlib import WIDE, figure


def on_circle(t):
    return ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))


P1 = (Q(-19, 10), Q(6, 5))
FIVE = [on_circle(t) for t in (Q(5, 2), Q(2, 5), Q(-1, 4), Q(-6, 5), Q(-9, 2))]   # P_2, ..., P_6
SIX = [P1, *FIVE]
assert all(x * x + y * y == 1 for x, y in FIVE) and P1[0] ** 2 + P1[1] ** 2 != 1   # not all on a conic


def det(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


assert all(det(*t) != 0 for t in combinations(SIX, 3))                             # no three on a line
assert 1 - 2 == 4 - 5 == -1                                                        # the squares of the two curves
CLASSES = 6 + 15 + 6
assert CLASSES == 27
A = 1.7

ALT = ("Six points in the plane. A straight line goes through P_1 and P_2. A conic goes through the five points P_2 to "
       "P_6. No three of the points are on a line.")


@figure("g14-rrsf-six-points", size=(WIDE, 2.3), alt=ALT)
def six_points(c):
    t = np.linspace(0, 2 * np.pi, 145)
    c.polyline([(A * np.cos(u), np.sin(u)) for u in t], color="series2", width=1.4)
    pts = [(A * float(x), float(y)) for x, y in SIX]
    a, b = np.array(pts[0]), np.array(pts[1])
    u = (b - a) / np.linalg.norm(b - a)
    c.segment(a - 0.7 * u, b + 3.35 * u, color="series1", width=1.4)
    for i, p in enumerate(pts, 1):
        c.point(p, color="ink", r=2.6)
        pos = {1: "above", 2: "above", 3: "above right", 4: "right", 5: "below", 6: "below left"}[i]
        c.label((p[0] - 0.06 * (i == 2), p[1]), f"P_{i}", pos=pos, size="small", gap=4.5)
    c.label((a + b) / 2, r"L - E_1 - E_2", pos="below left", size="small", color="series1")
    c.label((A * np.cos(-2.9) - 0.15, np.sin(-2.9)), r"2L - E_2 - \dots - E_6", pos="left", size="small", color="series2")

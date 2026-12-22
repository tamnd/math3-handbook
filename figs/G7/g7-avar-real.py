"""G7, Chapter 1, fig:avar-real. The real points of x^2 + y^2 = c for c = 1, 0 and -1.

For each line x = a with a = -3/2, -5/4, ..., 3/2 the program finds the number of real y with y^2 = c - a^2, and checks
it: for c = 1 it is 2, 1 or 0 for |a| < 1, |a| = 1 and |a| > 1. For c = 0 only a = 0 has a point, and for c = -1 no line
has one. The complex count is 2 on every line except those with a^2 = c.
"""

from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure

LINES = [F(k, 4) for k in range(-6, 7)]
real = lambda c, a: 0 if c - a * a < 0 else 1 if c == a * a else 2
assert [real(1, a) for a in LINES] == [0, 0, 1, 2, 2, 2, 2, 2, 2, 2, 1, 0, 0]
assert [real(0, a) for a in LINES] == [0] * 6 + [1] + [0] * 6
assert not any(real(-1, a) for a in LINES)
for c in (1, 0, -1):
    for a in LINES:
        assert len(np.unique(np.round(np.roots([1, 0, float(a * a - c)]), 9))) == (1 if a * a == c else 2)

ALT = ("Three panels with axes. Left, c = 1: a circle of radius 1. Middle, c = 0: one point at the origin. Right, c = -1: "
       "no point at all.")


@figure("g7-avar-real", size=(FULL, 1.75), panels=3, alt=ALT)
def real_points(*ps):
    for p, c in zip(ps, (1, 0, -1)):
        p.segment((-1.6, 0), (1.6, 0), color="muted", width=0.5)
        p.segment((0, -1.6), (0, 1.6), color="muted", width=0.5)
        if c == 1:
            p.circle((0, 0), 1.0, color="accent", width=1.2)
        if c == 0:
            p.point((0, 0), color="accent", r=2.4)
        p.caption = "$c = %d$" % c

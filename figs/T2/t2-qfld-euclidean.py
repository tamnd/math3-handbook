"""T2, Chapter 8, fig:qfld-euclidean. Unit discs around the integers of Q(sqrt(-11)) and of Q(sqrt(-15)).

The point farthest from the lattice Z + Zw, w = (1 + sqrt(d))/2, is the center of the circle through 0, 1, w. Its
distance r has r^2 = 9/11 for d = -11 and r^2 = 16/15 for d = -15. The program checks both with fractions, and that no
integer of Q(sqrt(-15)) lies nearer to the point 1/2 + (7/30) sqrt(-15).
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure


def center(d):
    """The number s with 1/2 + s sqrt(d) at the same distance from 0, 1 and w; and the square of the distance."""
    s = F(1, 4) * (1 + F(1, d))              # 1/4 - d s^2 = -d (1/2 - s)^2
    r2 = F(1, 4) - d * s * s
    assert r2 == -d * (F(1, 2) - s) ** 2
    near = min((F(1, 2) - F(2 * a + b, 2)) ** 2 - d * (s - F(b, 2)) ** 2 for a in range(-6, 7) for b in range(-6, 7))
    assert near == r2
    return s, r2


assert center(-11)[1] == F(9, 11) and center(-15) == (F(7, 30), F(16, 15))
XM, YM = 1.75, 2.35

ALT = ("Two panels of lattice points with unit discs around them. Left, for the discriminant -11, the discs cover the "
       "whole panel. Right, for -15, small white triangles remain between the discs, and one of them has a marked point "
       "at one half plus 7 thirtieths of the root of -15.")


@figure("t2-qfld-euclidean", size=(FULL, 3.3), panels=2, alt=ALT)
def plot(*cs):
    for c, d in zip(cs, (-11, -15)):
        h = math.sqrt(-d) / 2
        c.view(-XM, XM, -YM, YM)
        pts = [(a + b / 2, b * h) for a in range(-6, 7) for b in range(-3, 4)
               if abs(a + b / 2) < XM + 1 and abs(b * h) < YM + 1]
        for x, y in pts:
            c.region([(x + math.cos(t * math.pi / 60), y + math.sin(t * math.pi / 60)) for t in range(120)])
        for p in pts:
            c.circle(p, 1, color="accent", width=0.5)
        for x, y in pts:
            if abs(x) < XM and abs(y) < YM:
                c.point((x, y), color="ink", r=1.8)
        if d == -15:
            c.point((0.5, 7 / 30 * math.sqrt(15)), color="ink", hollow=True, r=1.6)
        c.caption = rf"$\mathbb{{Q}}(\sqrt{{{d}}})$"

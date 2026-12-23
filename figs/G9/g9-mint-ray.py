"""G9, Chapter 3, fig:mint-ray. A polygon, a point inside and three rays.

The point y is the origin. The good ray has the slope 0.38. The horizontal ray goes through the corners (1.9, 0) and (3.1, 0).
The dashed ray has the slope 0.07. All corners are rational. The program counts in fractions: the good ray and the dashed
ray meet three edges each, the horizontal ray meets four closed edges, and each other ray has an odd count.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

POLY = [(F(x), F(y)) for x, y in (("-1.5", "-1.1"), ("1.3", "-1.2"), ("1.9", "0"), ("1.4", "0.7"), ("2.6", "0.7"), ("3.1", "0"),
                                  ("4.2", "1.8"), ("0.9", "1.6"), ("-1.2", "1.2"))]
EDGES = list(zip(POLY, POLY[1:] + POLY[:1]))


def cuts(m, closed=False):
    """The points in which the ray (1, m) x, x > 0, meets the edges, without the corners or, if closed, with them."""
    out = []
    for (a, b), (c, d) in EDGES:
        s, t = b - m * a, d - m * c
        if s * t < 0 or (closed and s * t == 0 and s != t):
            x = a + (c - a) * s / (s - t)
            if x > 0:
                out.append((x, m * x))
    return sorted(out)


GOOD, PUSH = F("0.38"), F("0.07")
THREE, PUSHED, FLAT = cuts(GOOD), cuts(PUSH), cuts(F(0), closed=True)
assert len(THREE) == 3 and len(PUSHED) == 3 and len(FLAT) == 4
assert sorted(set(FLAT)) == [(F("1.9"), 0), (F("3.1"), 0)]
assert all(len(cuts(F(k, 97))) % 2 == 1 for k in range(-300, 300) if all(b * 97 != k * a for a, b in POLY))

ALT = ("A polygon with a hook on its right. From a point inside, one ray rises to the right and has three marked crossings with "
       "edges. A horizontal ray goes through two corners, marked with hollow dots. A dashed ray just above it has three "
       "crossings.")


@figure("g9-mint-ray", size=(FULL * 0.8, 2.2), alt=ALT)
def ray(ax):
    dots = lambda pts: [(float(x), float(y)) for x, y in pts]
    ax.view(-1.7, 5.1, -1.35, 2.1)
    ax.path(dots(POLY), color="ink", width=1.1, closed=True, fill=tint("muted", 0.9))
    for m, colour, dash, end in ((GOOD, "series1", "solid", 4.75), (PUSH, "series2", "dashed", 4.75), (F(0), "series2", "solid", 4.75)):
        ax.path([(0, 0), (end, float(m) * end)], color=colour, width=1.2, dash=dash, arrow="->")
    for p in dots(THREE):
        ax.point(p, color="series1", r=2.0)
    for p in dots(PUSHED):
        ax.point(p, color="series2", r=1.6)
    for p in dots(set(FLAT)):
        ax.point(p, color="series2", hollow=True, r=2.6)
    ax.point((0, 0), color="ink", r=2.2)
    ax.label((0, 0), r"\mathbf{y}", pos="left", gap=4)

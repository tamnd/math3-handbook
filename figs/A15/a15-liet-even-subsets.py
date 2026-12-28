"""A15, Chapter 9, fig:liet-even-subsets. The 28 pairs and the 35 divisions of eight letters into four and four."""

from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import FULL, figure

PAIRS = list(combinations(range(8), 2))
HALVES = [s for s in combinations(range(8), 4) if 0 in s]
assert len(PAIRS) == 28 and len(HALVES) == 35 and 1 + 28 + 35 == 2 ** 6


def corner(k, r=1.0):
    return (r * cos(pi / 2 - 2 * pi * k / 8), r * sin(pi / 2 - 2 * pi * k / 8))


ALT = ("Left: an octagon of eight numbered points 1 to 8 with all 28 segments between them, and Q = 1 below. Right: 35 small octagons of points in five rows of seven, and "
       "Q = 0 below. In each of them four points are full and four are empty, and each division into four and four appears once.")


@figure("a15-liet-even-subsets", size=(FULL, 2.75), alt=ALT)
def even_subsets(c):
    big, x0, y0 = 2.35, 4.9, 2.2
    for i, j in PAIRS:
        c.segment(corner(i, big), corner(j, big), color="accent", width=0.9)
    for k in range(8):
        c.point(corner(k, big), r=2.6)
        c.label(corner(k, big + 0.38), str(k + 1), pos="center", size="small")
    c.label((0, -big - 0.95), "Q = 1", pos="center", size="small")
    for n, s in enumerate(HALVES):
        cx, cy = x0 + 1.26 * (n % 7), y0 - 1.1 * (n // 7)
        for k in range(8):
            x, y = corner(k, 0.33)
            c.point((cx + x, cy + y), r=1.5, color="accent" if k in s else "ink", hollow=k not in s)
    c.label((x0 + 1.26 * 3, -big - 0.95), "Q = 0", pos="center", size="small")

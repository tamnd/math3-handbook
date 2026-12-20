"""D11, Chapter 5, fig:php-patterns. Klein's five points, and six points with no four-cup and no four-cap.

Left: five points in general position, three on the hull and two inside. The line through the two inner points
leaves two hull vertices on one side, and those four points form a convex quadrilateral. Right: six points with
distinct x-coordinates, no three on a line. The method: the program checks that no three points of either panel are
on a line, finds the hull of the left set, checks that the drawn quadrilateral is convex, and for the right set
lists every cup and every cap by brute force and checks that the longest of each has three points. Six points is
the largest such set, since C(4, 2) + 1 = 7 points force a four-cup or a four-cap.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def general(pts):
    return all(cross(a, b, c) != 0 for a, b, c in itertools.combinations(pts, 3))


# Left: Klein's five points.
TRI = [(0.0, 0.0), (4.0, 0.0), (2.0, 3.4)]
IN = [(1.4, 1.45), (2.7, 1.1)]
KLEIN = TRI + IN
assert general(KLEIN)
assert all(all(cross(TRI[i], TRI[(i + 1) % 3], p) > 0 for i in range(3)) for p in IN)
SIDE = [v for v in TRI if cross(IN[0], IN[1], v) < 0]
assert len(SIDE) == 2
MID = (sum(v[0] for v in IN + SIDE) / 4, sum(v[1] for v in IN + SIDE) / 4)
QUAD = sorted(IN + SIDE, key=lambda v: math.atan2(v[1] - MID[1], v[0] - MID[0]))
assert all(cross(QUAD[i], QUAD[(i + 1) % 4], QUAD[(i + 2) % 4]) > 0 for i in range(4))

# Right: six points with no four-cup and no four-cap.
SIX = [(0, 1), (1, 4), (2, 8), (3, 0), (4, 4), (5, 7)]
assert general(SIX)


def chains(pts, sign):
    pts = sorted(pts)
    out = []
    for k in range(3, len(pts) + 1):
        for c in itertools.combinations(pts, k):
            if all(sign * cross(c[i], c[i + 1], c[i + 2]) > 0 for i in range(k - 2)):
                out.append(c)
    return out


CUPS, CAPS = chains(SIX, 1), chains(SIX, -1)
assert max(len(c) for c in CUPS) == 3 and max(len(c) for c in CAPS) == 3
assert math.comb(4 + 4 - 4, 4 - 2) + 1 == 7
CUP = ((0, 1), (3, 0), (5, 7))
CAP = ((0, 1), (2, 8), (5, 7))
assert CUP in CUPS and CAP in CAPS

ALT = ("Left: five dots, three forming a large triangle and two inside it. A shaded quadrilateral joins the two "
       "inner dots and two corners of the triangle; it is convex. Right: six dots at heights 1, 4, 8, 0, 4, 7 from "
       "left to right. A cup through three of them bends upward and a cap through three bends downward; no four "
       "dots make a cup or a cap.")


@figure("d11-php-patterns", size=(FULL, 2.4), panels=2, alt=ALT)
def patterns(left, right):
    s = 0.62
    left.polygon([(x * s, y * s) for x, y in QUAD], color="series1", width=1.0, fill=tint("series1", 0.8))
    left.polygon([(x * s, y * s) for x, y in TRI], color=tint("ink", 0.4), width=0.6)
    for p in KLEIN:
        left.point((p[0] * s, p[1] * s), r=2.2)
    t = 0.24
    pts = [(x * 0.48, y * t) for x, y in SIX]
    right.path([(x * 0.48, y * t) for x, y in CUP], color="series1", width=1.1)
    right.path([(x * 0.48, y * t) for x, y in CAP], color="series2", width=1.1, dash="dashed")
    for p in pts:
        right.point(p, r=2.2)
    right.text((2.5 * 0.48, -0.45), "solid: a cup;  dashed: a cap", size="footnotesize")

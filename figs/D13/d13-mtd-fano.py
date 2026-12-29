"""D13, Chapter 8, fig:mtd-fano. The Fano matroid and the non-Fano matroid as pictures. Checked: the dependent sets
of three of the seven nonzero vectors of F_2^3 are the seven lines (three sides, three lines through 111, and
{110, 101, 011}); over Q the first six stay dependent and {110, 101, 011} has determinant 2, so it is independent;
the three points of each drawn straight line are collinear in the picture, and 110, 101, 011 lie on the circle
about the center of the triangle through which the picture draws the seventh line."""

import math
from itertools import combinations

from mhb.figlib import figure

PTS = ["100", "010", "001", "110", "101", "011", "111"]
VEC = {p: tuple(int(ch) for ch in p) for p in PTS}


def det(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


LINES2 = [T for T in combinations(PTS, 3) if det(*(VEC[x] for x in T)) % 2 == 0]
assert len(LINES2) == 7
CIRCLE = ("110", "101", "011")
assert CIRCLE in LINES2
assert [T for T in LINES2 if det(*(VEC[x] for x in T)) != 0] == [CIRCLE]
assert det(*(VEC[x] for x in CIRCLE)) in (2, -2)

H = math.sqrt(3)
AT = {"100": (0.0, 0.0), "010": (2.0, 0.0), "001": (1.0, H)}
AT["110"] = (1.0, 0.0)
AT["101"] = (0.5, H / 2)
AT["011"] = (1.5, H / 2)
AT["111"] = (1.0, H / 3)
STRAIGHT = [T for T in LINES2 if T != CIRCLE]
for T in STRAIGHT:
    (x0, y0), (x1, y1), (x2, y2) = (AT[x] for x in T)
    assert abs((x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)) < 1e-9
R = H / 3
assert all(abs(math.dist(AT[x], AT["111"]) - R) < 1e-9 for x in CIRCLE)


def ends(T):
    pts = [AT[x] for x in T]
    best = max(combinations(pts, 2), key=lambda pq: math.dist(*pq))
    return best


POSL = {"100": "below left", "010": "below right", "001": "above", "110": "below", "101": "left", "011": "right",
        "111": 0}

ALT = ("Two panels. Left: an equilateral triangle with the corners 100 (bottom left), 010 (bottom right) and 001 "
       "(top), the midpoints 110 (bottom), 101 (left side) and 011 (right side), and the center 111. From each "
       "corner one line goes through the center to the midpoint of the opposite side, and a circle passes through "
       "the three midpoints. Right: the same seven points and six straight lines, with no circle.")


@figure("d13-mtd-fano", size=(4.2, 2.0), panels=2, aspect="equal", alt=ALT)
def fano(left, right):
    for c, circ in ((left, True), (right, False)):
        for T in STRAIGHT:
            p, q = ends(T)
            c.segment(p, q, color="accent", width=1.0)
        if circ:
            c.circle(AT["111"], R, color="accent", width=1.0)
        for x in PTS:
            c.point(AT[x], label=x, pos=POSL[x], r=2.2, size="footnotesize")
    left.caption = r"$F_7$ over $\mathbb{F}_2$"
    right.caption = r"$F_7^-$ over $\mathbb{Q}$"

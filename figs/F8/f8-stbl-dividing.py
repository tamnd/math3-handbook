"""F8, Chapter 12, fig:stbl-dividing. Lines with no common point of three, and lines through one point.

The program takes six lines y = s x + t on each side. On the left it checks that any two lines meet in one point and that
no three have a common point. On the right all six go through (0, 0).
"""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure
from mhb.figlib.geom import clip_line

LEFT = [(F(-3, 2), F(3, 10)), (F(-7, 10), F(7, 10)), (F(-1, 10), F(-3, 5)), (F(2, 5), F(1, 5)), (F(1), F(-7, 10)),
        (F(12, 5), F(1, 2))]
RIGHT = [(s, F(0)) for s, _ in LEFT]


def det3(p, q, r):
    (a, b), (c, d), (e, f) = p, q, r
    return a * (d - f) - b * (c - e) + (c * f - d * e)


assert all(p[0] != q[0] for p, q in combinations(LEFT, 2))
assert all(det3(*t) != 0 for t in combinations(LEFT, 3))
assert all(det3(*t) == 0 for t in combinations(RIGHT, 3))
assert all(s * 0 + t == 0 for s, t in RIGHT)

ALT = ("Two square pictures with six lines each. On the left the lines cross each other in pairs, and no point lies on "
       "three of them. On the right all six lines go through one marked point.")


@figure("f8-stbl-dividing", size=(FULL * 0.85, 2.15), alt=ALT)
def dividing(c):
    r = 1.9
    for ox, lines in ((0.0, LEFT), (5.4, RIGHT)):
        for k, (s, t) in enumerate(lines):
            p, q = clip_line((0, float(t)), (1, float(s)), (-r, r, -r, r))
            c.segment((p[0] + ox, p[1]), (q[0] + ox, q[1]), color="accent" if k == 4 else "ink", width=0.9)
        c.polygon([(ox - r, -r), (ox + r, -r), (ox + r, r), (ox - r, r)], color="light", width=0.5)
    c.point((5.4, 0), r=2.8)
    c.label((0, -r - 0.4), "x_2 = b_i x_1 + b'_i", pos="center", size="small")
    c.label((5.4, -r - 0.4), "x_2 = b_i x_1", pos="center", size="small")

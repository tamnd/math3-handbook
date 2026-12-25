"""T8, Chapter 8, fig:drot-index. The 140 points of the box 6 x 4 x 3 and the plane j1/6 + j2/4 + j3/3 = 1.

The program counts the points under the plane, and those under and on the plane of weight 3/2, with fractions.
"""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import figure, tint

BOX = list(product(range(7), range(5), range(4)))


def weight(j):
    return F(j[0], 6) + F(j[1], 4) + F(j[2], 3)


UNDER = [j for j in BOX if weight(j) < 1]
assert len(BOX) == 140 and len(UNDER) == 27
assert sum(weight(j) < F(3, 2) for j in BOX) == 66 and sum(weight(j) == F(3, 2) for j in BOX) == 8


def pr(j):
    return (j[0] + 0.42 * j[1], 1.3 * j[2] + 0.31 * j[1])


FLAT = [pr(j) for j in BOX]
assert min((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for i, a in enumerate(FLAT) for b in FLAT[:i]) > 0.09
EDGES = [(a, b) for a in product((0, 6), (0, 4), (0, 3)) for b in product((0, 6), (0, 4), (0, 3))
         if a < b and sum(u != v for u, v in zip(a, b)) == 1]
assert len(EDGES) == 12

ALT = ("A box in perspective with 7 x 5 x 4 = 140 lattice points. The j_1 axis runs to the right up to 6, the j_2 axis to the back up "
       "to 4, the j_3 axis up to 3. A shaded triangle joins the points 6, 4 and 3 on the three axes. The 27 points between the corner "
       "0 and the triangle are hollow, the other points are filled.")


@figure("t8-drot-index", size=(4.8, 3.2), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.3, 8.6, -0.7, 5.6)
    for a, b in EDGES:
        c.path([pr(a), pr(b)], color="light", width=0.7)
    c.polygon([pr((6, 0, 0)), pr((0, 4, 0)), pr((0, 0, 3))], fill=tint("series2", 0.75), color="series2", width=0.9)
    for j in BOX:
        if weight(j) < 1:
            c.point(pr(j), color="series2", hollow=True, r=1.9)
        else:
            c.point(pr(j), color="series1", r=1.3)
    c.label(pr((0, 0, 0)), "0", pos="below left", size="footnotesize")
    c.label(pr((6, 0, 0)), "j_1 = 6", pos="below", size="footnotesize")
    c.label(pr((6, 4, 0)), "j_2 = 4", pos="right", size="footnotesize")
    c.label(pr((0, 0, 3)), "j_3 = 3", pos="left", size="footnotesize")

"""P8, Chapter 9, fig:vcu-rectangles. Four points that rectangles shatter, and five points.

The program checks that the smallest rectangle around each of the 16 subsets of the four points holds no other point, and
that the smallest rectangle around the four outer points of panel (b) holds the fifth one.
"""

import itertools

from mhb.figlib import FULL, figure

FOUR = [(-1.2, 0.2), (1.2, -0.2), (0.2, 1.1), (-0.2, -1.1)]
FIVE = [(-1.2, 0.3), (1.2, -0.4), (0.5, 1.1), (-0.3, -1.1), (0.1, 0.1)]


def hull(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)


def inside(p, r):
    return r[0] <= p[0] <= r[1] and r[2] <= p[1] <= r[3]


for k in range(1, 5):
    for s in itertools.combinations(range(4), k):
        r = hull([FOUR[i] for i in s])
        assert {i for i in range(4) if inside(FOUR[i], r)} == set(s)
assert inside(FIVE[4], hull(FIVE[:4]))
DRAWN = [((0,), 0.16), ((0, 2), 0.09), ((1, 3), 0.09), ((1, 2, 3), 0.2)]

ALT = ("(a) Four points at the left, right, top and bottom, with four rectangles around one, two, two and three of "
       "them. (b) Four outer points with the smallest rectangle around them. A fifth point is inside.")


@figure("p8-vcu-rectangles", size=(0.85 * FULL, 1.75), panels=2, alt=ALT)
def rectangles(a, b):
    for s, pad in DRAWN:
        x0, x1, y0, y1 = hull([FOUR[i] for i in s])
        a.polygon([(x0 - pad, y0 - pad), (x1 + pad, y0 - pad), (x1 + pad, y1 + pad), (x0 - pad, y1 + pad)],
                  color="accent", width=0.9)
        assert {i for i in range(4) if inside(FOUR[i], (x0 - pad, x1 + pad, y0 - pad, y1 + pad))} == set(s)
    for p in FOUR:
        a.point(p, color="ink", r=2.0)
    x0, x1, y0, y1 = hull(FIVE[:4])
    b.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", width=0.9)
    for p in FIVE[:4]:
        b.point(p, color="ink", r=2.0)
    b.point(FIVE[4], color="ink", r=2.0, hollow=True)

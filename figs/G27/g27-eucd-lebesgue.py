"""G27, Chapter 6, fig:eucd-lebesgue. A closed cover of the square by four sets, with its two triple points.

The square I^2 is drawn as [0, 3] x [0, 3]. The cover of ex:eucd-four-sets is F_1 = [0, 2/3] x [0, 1/2],
F_2 = [2/3, 1] x [0, 1/2], F_3 = [0, 1/3] x [1/2, 1] and F_4 = [1/3, 1] x [1/2, 1]. The program checks that no set
meets two opposite sides, counts the sets at each corner of the rectangles with exact fractions, and finds the
points that lie in three sets. No point lies in four.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

S = 3
RECTS = {
    "F_1": (Fr(0), Fr(2, 3), Fr(0), Fr(1, 2)),
    "F_2": (Fr(2, 3), Fr(1), Fr(0), Fr(1, 2)),
    "F_3": (Fr(0), Fr(1, 3), Fr(1, 2), Fr(1)),
    "F_4": (Fr(1, 3), Fr(1), Fr(1, 2), Fr(1)),
}


def inside(r, x, y):
    return r[0] <= x <= r[1] and r[2] <= y <= r[3]


# no set meets two opposite sides
for r in RECTS.values():
    assert not (r[0] == 0 and r[1] == 1) and not (r[2] == 0 and r[3] == 1)

# the sets are rectangles, so the largest count is reached at a corner of some rectangle
XS = sorted({r[0] for r in RECTS.values()} | {r[1] for r in RECTS.values()})
YS = sorted({r[2] for r in RECTS.values()} | {r[3] for r in RECTS.values()})
COUNT = {(x, y): sum(inside(r, x, y) for r in RECTS.values()) for x in XS for y in YS}
assert min(COUNT.values()) >= 1 and max(COUNT.values()) == 3
TRIPLE = sorted(q for q, k in COUNT.items() if k == 3)
assert TRIPLE == [(Fr(1, 3), Fr(1, 2)), (Fr(2, 3), Fr(1, 2))]

TINT = {"F_1": ("accent", 0.75), "F_2": ("muted", 0.8), "F_3": ("muted", 0.8), "F_4": ("ink", 0.92)}

ALT = ("A square cut into four closed rectangles. F_1 is the lower left part, two thirds wide and half high; F_2 is "
       "the lower right part; F_3 is the upper left part, one third wide; F_4 is the upper right part. The sides "
       "are labelled A_1 on the left, B_1 on the right, A_2 at the bottom and B_2 at the top. Two marked points on "
       "the middle line, at one third and two thirds of the width, each lie in three of the rectangles.")


@figure("g27-eucd-lebesgue", size=(FULL * 0.6, 2.5), panels=1, alt=ALT)
def plot(c):
    for name, r in RECTS.items():
        x0, x1, y0, y1 = (float(S * v) for v in r)
        col, k = TINT[name]
        c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=col, k=k, edge="ink")
        # the label sits at the centre, at least 0.5 from each edge
        assert min(x1 - x0, y1 - y0) >= 1.0
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), name, pos="center")
    for x, y in TRIPLE:
        c.point((float(S * x), float(S * y)), color="ink", r=2.2)
    c.label((0, S / 2), "A_1", pos="left")
    c.label((S, S / 2), "B_1", pos="right")
    c.label((S / 2, 0), "A_2", pos="below")
    c.label((S / 2, S), "B_2", pos="above")
    c.view(-0.5, S + 0.5, -0.35, S + 0.35)

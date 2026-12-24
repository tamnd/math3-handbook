"""D7, Chapter 9, fig:capm-opening. The 81 points of the space of dimension 4 over the field with 3 elements as nine 3 by 3
squares, with the 20 points other than 0 on the quadric x1^2 + x2^2 + x3^2 = x4^2. Checked: there are 20 of them, no three
different ones have the sum 0, and every other point makes a line with two of them."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations, product  # noqa: E402

ALL = list(product(range(3), repeat=4))
CAP = {p for p in ALL if any(p) and (p[0] ** 2 + p[1] ** 2 + p[2] ** 2 - p[3] ** 2) % 3 == 0}


def third(p, q):
    return tuple(-(a + b) % 3 for a, b in zip(p, q))


assert len(ALL) == 81 and len(CAP) == 20
assert all(third(p, q) not in CAP for p, q in combinations(CAP, 2))
THIRDS = {third(p, q) for p, q in combinations(CAP, 2)}
assert THIRDS | CAP == set(ALL)

ORDER = [2, 0, 1]  # the order on each axis, so that the origin is in the middle
ALT = ("Nine squares in three rows and three columns, each with nine points. Twenty of the 81 points are filled. The "
       "middle square has four filled points at its corners. The four squares beside it have two each, one above and one "
       "below the middle point. The four corner squares have two each, on the left and right of the middle point.")


@figure("d7-capm-opening", size=(FULL, 3.3), aspect="equal", alt=ALT)
def draw(c):
    for i, a in enumerate(ORDER):
        for j, b in enumerate(ORDER):
            x, y = 3.6 * i, 3.6 * j
            c.polygon([(x - 0.5, y - 0.5), (x + 2.5, y - 0.5), (x + 2.5, y + 2.5), (x - 0.5, y + 2.5)], color="muted",
                      width=style.CTRL)
            for k, s in enumerate(ORDER):
                for m, t in enumerate(ORDER):
                    q = (x + k, y + m)
                    if (a, b, s, t) in CAP:
                        c.point(q, color="accent", r=3.0)
                    else:
                        c.point(q, color="muted", r=1.1)
        c.label((3.6 * i + 1, -0.75), "x_1 = %d" % a, pos="below", size="footnotesize")
        c.label((-0.75, 3.6 * i + 1), "x_2 = %d" % a, pos="left", size="footnotesize")

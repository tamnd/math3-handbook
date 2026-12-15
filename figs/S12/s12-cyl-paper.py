"""S12, Chapter 11, fig:cyl-paper. Three stacks of 16 equal sheets of paper. (a) The sheets lie straight on each
other: a box. (b) Each sheet is pushed the same small step to the right: a slanted prism. (c) The sheets are pushed
by different steps: a solid with curved sides. All three stacks have the same height, and every sheet keeps its area.

Method: each sheet is a thin box from s12kit_cyl.prism(), 2 by 1.4 and 0.12 high, drawn from the bottom sheet up. In
(b) sheet k moves by 0.07 k to the right; in (c) by 0.5 sin(k pi / 15) to the right. The code checks that the three
stacks have the same height and the same number of sheets of the same area.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import E1, poly_area, prism  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N, A, B, T = 16, 2.0, 1.4, 0.12
SIDE = (E1[0] / math.hypot(E1[0], E1[1]), E1[1] / math.hypot(E1[0], E1[1]))
SHEET = [(0, 0, 0), (A, 0, 0), (A, B, 0), (0, B, 0)]


def shifts(kind: str) -> list:
    if kind == "straight":
        return [0.0] * N
    if kind == "slanted":
        return [0.07 * k for k in range(N)]
    return [0.5 * math.sin(k * math.pi / (N - 1)) for k in range(N)]


STACKS = {k: shifts(k) for k in ("straight", "slanted", "curved")}
assert all(len(s) == N for s in STACKS.values()) and abs(poly_area(SHEET) - A * B) < 1e-12


def stack(c, kind):
    for k, s in enumerate(STACKS[kind]):
        base = [(x + s * SIDE[0], y + s * SIDE[1], k * T) for x, y, _ in SHEET]
        prism(c, base, (0, 0, T), width=0.45, hidden=False)


@figure("s12-cyl-paper", size=(WIDE, 1.6), panels=3, alt="Three stacks of sixteen equal sheets of paper, all of the same height. The first is a straight box. In the second, each sheet sits a little to the right of the one under it, so the stack leans. In the third, the sheets are pushed by different amounts, so the sides of the stack are curved.")
def paper(a, b, c):
    stack(a, "straight")
    a.caption = "straight"
    stack(b, "slanted")
    b.caption = "slanted"
    stack(c, "curved")
    c.caption = "curved"

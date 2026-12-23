"""D7, Chapter 3, fig:zara-opening. A 7 by 7 matrix with 21 ones and no rectangle, and the Fano plane.

The method: the columns of the matrix are the seven lines 123, 145, 167, 246, 257, 347, 356. The program checks that every
two points are on exactly one line. In the drawing 1, 3, 5 are the corners, 2, 4, 6 the middles of the sides and 7 the
center, and the program checks that the points of each line except 246 are on a straight line and that 2, 4, 6 are on the
circle.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure
from zarakit import FANO, board, rectangles

assert sum(len(s) for s in FANO) == 21 and rectangles(FANO) == 0
assert all(sum({a, b} <= s for s in FANO) == 1 for a, b in combinations(range(1, 8), 2))

H = 3.2 * math.sqrt(3)
CORNER = {1: (0.0, H), 3: (-3.2, 0.0), 5: (3.2, 0.0)}


def mid(a, b):
    return (CORNER[a][0] + CORNER[b][0]) / 2, (CORNER[a][1] + CORNER[b][1]) / 2


POS = CORNER | {2: mid(1, 3), 4: mid(1, 5), 6: mid(3, 5), 7: (0.0, H / 3)}
CIRCLE = {2, 4, 6}
for s in FANO:
    p, q, r = (POS[i] for i in sorted(s))
    area = (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])
    assert (abs(area) < 1e-9) == (s != CIRCLE)
assert all(abs(math.dist(POS[i], POS[7]) - H / 3) < 1e-9 for i in CIRCLE)

ALT = ("Two panels. First, a board with 7 rows and 7 columns and 21 filled cells, three in each row and in each column. "
       "Second, the Fano plane: a triangle with the corners 1, 3, 5, the middles 2, 4, 6 of its sides, the center 7, "
       "three sides, three segments through the center, and a circle through 2, 4 and 6.")


@figure("d7-zara-opening", size=(FULL, 2.6), panels=2, aspect="equal", alt=ALT)
def opening(a, b):
    board(a, FANO, 7)
    b.circle(POS[7], H / 3, color="accent", width=1.2)
    for s in FANO:
        if s != CIRCLE:
            p, q = max(combinations(s, 2), key=lambda e: math.dist(POS[e[0]], POS[e[1]]))
            b.segment(POS[p], POS[q], color="ink", width=1.0)
    side = {1: "above", 2: "above left", 3: "below left", 4: "above right", 5: "below right", 6: "below", 7: "above right"}
    for i, p in POS.items():
        b.point(p, r=2.4)
        q = (p[0] + 0.12, p[1] + 0.2) if i == 7 else p
        b.label(q, str(i), pos=side[i], size="small")

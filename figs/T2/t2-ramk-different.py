"""T2, Chapter 4, fig:ramk-different. Z[sqrt(-5)] inside its dual for the trace, in the plane of the complex numbers.

The dual has the basis 1/2, sqrt(-5)/10. The program checks the traces of products of the two bases, and that a cell of
the ring contains exactly 20 points of the dual, so 20 cells.
"""

import math
from fractions import Fraction as F

from mhb.figlib import WIDE, figure

S = math.sqrt(5)


def trace(u, v):
    """The trace of (u0 + u1 sqrt(-5))(v0 + v1 sqrt(-5))."""
    return 2 * (u[0] * v[0] - 5 * u[1] * v[1])


RING, DUAL = [(F(1), F(0)), (F(0), F(1))], [(F(1, 2), F(0)), (F(0), F(-1, 10))]
assert [[trace(u, v) for v in DUAL] for u in RING] == [[1, 0], [0, 1]]
CELL = [(F(a, 2), F(b, 10)) for a in range(-4, 5) for b in range(-20, 21)
        if 0 <= F(a, 2) < 1 and 0 <= F(b, 10) < 1]
assert len(CELL) == 20

ALT = ("A fine grid of small points with steps 1/2 across and sqrt(5)/10 up, and large points with steps 1 and sqrt(5). "
       "A cell of the large points is shaded, and it is divided into 20 cells of the fine grid.")


@figure("t2-ramk-different", size=(WIDE * 0.9, 2.9), alt=ALT)
def plot(c):
    c.region([(0, 0), (1, 0), (1, S), (0, S)], color="accent")
    for b in range(11):
        c.segment((0, b * S / 10), (1, b * S / 10), color="muted", width=0.35)
    c.segment((0.5, 0), (0.5, S), color="muted", width=0.35)
    c.path([(0, 0), (1, 0), (1, S), (0, S)], closed=True, color="accent", width=0.9)
    for a in range(-3, 6):
        for b in range(-2, 13):
            ring = a % 2 == 0 and b % 10 == 0
            c.point((a / 2, b * S / 10), color="accent" if ring else "ink", r=3.0 if ring else 1.0)
    c.label((0, 0), "0", pos="below left", size="footnotesize", halo=True, gap=3.5)
    c.label((1, 0), "1", pos="below right", size="footnotesize", halo=True, gap=3.5)
    c.label((0, S), r"\sqrt{-5}", pos="above left", size="footnotesize", halo=True, gap=3.5)

"""G9, Chapter 1, fig:msrd-sum. The first two steps of K x K and three lines x + y = c.

Step n of K x K has 4^n squares of side 3^-n. The program checks that the lines for c = 0.5, 1.1 and 1.75 meet a square
of each of the steps 1 to 6, and that the shadows [a + b, a + b + 2/3^n] of the squares cover [0, 2].
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

LINES = (0.5, 1.1, 1.75)


def left(n):
    ends = [0.0]
    for i in range(1, n + 1):
        ends = [e for a in ends for e in (a, a + 2 * 3.0 ** -i)]
    return ends


for n in range(1, 7):
    side = 3.0 ** -n
    low = sorted({round(a + b, 12) for a, b in itertools.product(left(n), repeat=2)})
    assert low[0] == 0 and np.isclose(low[-1] + 2 * side, 2) and all(q <= p + 2 * side + 1e-9 for p, q in zip(low, low[1:]))
    for c in LINES:
        assert any(a <= c <= a + 2 * side for a in low)

ALT = ("Two panels with the unit square. On the left, four shaded squares of side one third in the corners. On the right, "
       "sixteen shaded squares of side one ninth, four in each corner. In both panels the same three lines fall from the "
       "upper left to the lower right. Each line meets at least one shaded square in each panel, and these squares are "
       "darker.")


@figure("g9-msrd-sum", size=(FULL, 2.9), panels=2, alt=ALT)
def total(*panels):
    for n, c in zip((1, 2), panels):
        c.view(-0.12, 1.3, -0.12, 1.12)
        side = 3.0 ** -n
        for a, b in itertools.product(left(n), repeat=2):
            hit = any(a + b <= v <= a + b + 2 * side for v in LINES)
            c.region([(a, b), (a + side, b), (a + side, b + side), (a, b + side)], color="series1", k=0.45 if hit else 0.82,
                     edge="series1")
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
        for v in LINES:
            lo, hi = max(-0.06, v - 1.06), min(1.06, v + 0.06)
            c.segment((lo, v - lo), (hi, v - hi), color="series2", width=1.1)
        c.label((0.56, -0.06), r"c = 0.5", pos="right", color="series2", size="footnotesize")
        c.label((1.06, 0.04), r"c = 1.1", pos="right", color="series2", size="footnotesize")
        c.label((1.06, 0.69), r"c = 1.75", pos="right", color="series2", size="footnotesize")

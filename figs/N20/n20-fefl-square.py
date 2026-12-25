"""N20, Chapter 9, fig:fefl-square. Four corners of a square with alternating signs, and the two fillings of least mass.

The program checks the boundary of both pairs of segments, and that the distance function of the two negative corners gives the bound 2.
"""

import math

from mhb.figlib import FULL, figure

SIGNS = {(1, 0): 1, (0, 1): 1, (0, 0): -1, (1, 1): -1}
FLAT = [((0, 0), (1, 0)), ((1, 1), (0, 1))]
TALL = [((0, 0), (0, 1)), ((1, 1), (1, 0))]
for pair in (FLAT, TALL):
    ends = {}
    for p, q in pair:
        ends[q] = ends.get(q, 0) + 1
        ends[p] = ends.get(p, 0) - 1
    assert ends == SIGNS and sum(math.dist(p, q) for p, q in pair) == 2
assert sum(s * min(math.dist(p, (0, 0)), math.dist(p, (1, 1))) for p, s in SIGNS.items()) == 2
ALT = ("Two panels with the four corners of a square. The lower right and the upper left corner have the sign plus, the other two the sign "
       "minus. (a) Two horizontal sides with arrows from minus to plus. (b) Two vertical sides with arrows from minus to plus.")


@figure("n20-fefl-square", size=(FULL * 0.95, 1.75), panels=2, share=True, ratios=[1, 1], alt=ALT)
def draw(one, two):
    for c, pair in ((one, FLAT), (two, TALL)):
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="light", width=0.6)
        for (a, b), (x, y) in pair:
            c.segment((a, b), (x, y), color="series1", width=1.8)
            c.arrow((a + 0.5 * (x - a), b + 0.5 * (y - b)), (a + 0.58 * (x - a), b + 0.58 * (y - b)), color="series1", width=1.8)
        for (x, y), s in SIGNS.items():
            c.point((x, y), color="series2" if s > 0 else "ink", r=2.2)
            c.label((x, y), "+" if s > 0 else "-", pos="right" if x else "left", color="series2" if s > 0 else "ink", gap=5)

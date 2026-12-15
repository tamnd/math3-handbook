"""N3, Chapter 4, fig:cpt-lebesgue-number.

A Lebesgue number of a cover. The compact set K is the rectangle [0, 4] x [0, 1.6], covered by four open discs
U_1, ..., U_4. A number δ > 0 is a Lebesgue number of the cover when each ball of radius δ about a point of K lies
inside one of the discs. The largest such δ is the least value over K of f(x) = max_i (r_i - |x - c_i|).

The method: the program evaluates f on a fine grid of K, checks that it is positive, and draws the ball of radius δ
about the point where f is least, inside the disc that achieves the maximum there.
"""

import math

import numpy as np

from mhb.figlib import figure

DISCS = [((0.5, 0.8), 1.25), ((1.85, 0.8), 1.2), ((3.15, 1.05), 1.2), ((3.4, 0.2), 1.0)]


def f(x, y):
    return max(r - math.dist((x, y), cc) for cc, r in DISCS)


GRID = [(x, y) for x in np.linspace(0, 4, 161) for y in np.linspace(0, 1.6, 65)]
VALS = [f(*p) for p in GRID]
DELTA = min(VALS)
WORST = GRID[VALS.index(DELTA)]
assert DELTA > 0.1
BEST = max(range(4), key=lambda i: DISCS[i][1] - math.dist(WORST, DISCS[i][0]))
assert math.dist(WORST, DISCS[BEST][0]) + DELTA <= DISCS[BEST][1] + 1e-12
ALT = ("A shaded rectangle K is covered by four overlapping circles U1 to U4. A small circle of radius delta sits "
       "at the point of the rectangle that is hardest to cover, on the bottom edge where two circles meet, and it "
       "lies inside one of the circles.")


@figure("n3-cpt-lebesgue-number", size=(3.9, 2.3), alt=ALT)
def leb(c):
    c.view(-0.85, 4.75, -0.85, 2.3)
    c.region([(0, 0), (4, 0), (4, 1.6), (0, 1.6)], k=0.8)
    c.polygon([(0, 0), (4, 0), (4, 1.6), (0, 1.6)], color="ink", width=0.7)
    c.label((0.15, 0.15), "K", pos="above right", size="footnotesize")
    labs = [(-0.55, 1.9), (1.3, -0.55), (4.3, 2.0), (4.5, -0.45)]
    for i, (cc, r) in enumerate(DISCS):
        c.circle(cc, r, color="muted", width=0.7, dash="dashed")
        c.label(labs[i], f"U_{i + 1}", pos="center", size="footnotesize")
    c.circle(WORST, DELTA, color="accent", width=1.0)
    c.point(WORST, color="accent", r=0.9)
    c.circle(DISCS[BEST][0], DISCS[BEST][1], color="accent", width=0.9)
    c.segment((WORST[0], WORST[1] - DELTA), (WORST[0], -0.52), color="accent", width=0.4)
    c.label((WORST[0], -0.52), r"B(x, \delta)", pos="below", size="scriptsize", color="accent")

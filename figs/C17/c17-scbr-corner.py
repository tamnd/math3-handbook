"""C17, Chapter 11, fig:scbr-corner. The segments in the proof of part 2 of prop:scbr-lower-bound, k = 2.

The square is (0, 1)^2 with the corner xbar = (0, 0), p_1 = e_1, p_2 = e_2 and eps = 1/4. From z = eps (p_1 + p_2) the
segment z + t p_1 runs to the right. For each t the point (z + t p_1) - (eps + t) p_1 = xbar + eps p_2 is outside the
open square, and the program checks for the logarithmic barrier that its local distance from z + t p_1 is at least 1.
"""

import numpy as np

from _scbr import Polygon

from mhb.figlib import figure

SQ = Polygon([(-1, 0), (0, -1), (1, 0), (0, 1)], [0, 0, 1, 1])
EPS = 0.25
Z = np.array([EPS, EPS])
for t in np.linspace(0, 0.7, 71):
    y = Z + t * np.array([1.0, 0.0])
    assert SQ.inside(y) and not SQ.inside((0, EPS))
    assert SQ.local(y, (0, EPS)) >= 1 - 1e-12

ALT = ("The lower left corner of a shaded square, with the corner point xbar at the origin. The point z lies on the "
       "diagonal at (1/4, 1/4). A thick arrow p_1 goes right from z, and a thick arrow p_2 goes up from z. Hollow dots "
       "on the two sides of the square mark the outside points xbar + eps p_2 on the left side at height 1/4 and "
       "xbar + eps p_1 on the bottom side. A dot on the arrow p_1 marks z + t p_1, and a brace below "
       "the arrow, from the hollow dot on the left side to this dot, is marked (eps + t) p_1.")


@figure("c17-scbr-corner", size=(2.8, 2.4), alt=ALT)
def corner(a):
    a.view(-0.35, 1.15, -0.25, 1.05)
    a.region([(0, 0), (1.05, 0), (1.05, 1.0), (0, 1.0)], color="muted")
    a.segment((0, 0), (1.05, 0), color="ink", width=0.8)
    a.segment((0, 0), (0, 1.0), color="ink", width=0.8)
    a.point((0, 0), r"\bar x", pos="below left", color="ink")
    a.arrow(Z, Z + (0.65, 0), color="accent", width=1.2, label="p_1", pos="below")
    a.arrow(Z, Z + (0, 0.65), color="accent", width=1.2, label="p_2", pos="left")
    a.point(Z, "z", pos="above left", color="accent", gap=3)
    a.point((0, EPS), color="ink", hollow=True)
    a.point((EPS, 0), color="ink", hollow=True)
    a.point(Z + (0.4, 0), color="accent")
    a.brace((0.65, EPS), (0, EPS), r"(\varepsilon + t) p_1", size="small")
    a.label((0, EPS), r"\bar x + \varepsilon p_2", pos="left", gap=3, size="small")
    a.label((EPS, 0), r"\bar x + \varepsilon p_1", pos="below right", gap=3, size="small")

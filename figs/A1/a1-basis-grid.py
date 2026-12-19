"""A1, Chapter 5, fig:basis-grid. Coordinates of x = (4, 5) in two bases of R^2.

(a) The basis b1 = (2, 1), b2 = (1, 2): its grid of the points i b1 + j b2, over the light square grid, and the
path b1 then 2 b2 to x, so [x]_B = (1, 2). (b) The standard basis: the path 4 e1 then 5 e2 to x. The method: the
program solves [b1 b2] c = x and checks c = (1, 2).
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint
from mhb.figlib.linalg import lattice

B1, B2 = np.array([2.0, 1.0]), np.array([1.0, 2.0])
X = np.array([4.0, 5.0])
C = np.linalg.solve(np.column_stack([B1, B2]), X)
assert np.allclose(C, [1, 2])
E1, E2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
O = np.zeros(2)

ALT = ("Two panels. Left: a slanted grid made from the arrows b1 = (2, 1) and b2 = (1, 2), with a path of one step "
       "along b1 and two steps along b2 to the point x = (4, 5). Right: the square grid, with a path of four steps "
       "to the right and five steps up to the same point.")


@figure("a1-basis-grid", size=(FULL, 2.5), panels=2, alt=ALT)
def grid(a, b):
    for c in (a, b):
        c.view(-1.0, 5.6, -0.8, 5.8)
        c.grid(-1, 5.5, -0.5, 5.5, step=1.0)
        c.segment((-1.0, 0), (5.6, 0), color="muted", width=style.AXIS)
        c.segment((0, -0.8), (0, 5.8), color="muted", width=style.AXIS)
    lattice(a, B1, B2, -1, 3, -1, 3, color=tint("accent", 0.5), width=0.5)
    a.helper(B1, B1 + B2)
    a.helper(B1 + B2, X)
    a.arrow(O, B1, label=r"\mathbf{b}_1", pos="below right", at=0.7)
    a.arrow(O, B2, label=r"\mathbf{b}_2", pos="above left", at=0.7)
    a.arrow(O, X, color="accent", width=style.CURVE)
    a.point(X, r"\mathbf{x}", pos="above right", color="accent")
    for it in a.items:  # the labels sit on the lattice: clear it behind them
        if it["kind"] == "label":
            it["halo"] = True
    a.caption = r"$[\mathbf{x}]_{\mathcal{B}} = (1, 2)$"
    b.helper(4 * E1, X)
    b.helper(O, 4 * E1)
    b.arrow(O, E1, label=r"\mathbf{e}_1", pos="below")
    b.arrow(O, E2, label=r"\mathbf{e}_2", pos="left")
    b.arrow(O, X, color="accent", width=style.CURVE)
    b.point(X, r"\mathbf{x}", pos="above right", color="accent")
    b.caption = r"standard coordinates $(4, 5)$"

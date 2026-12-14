"""A1, Chapter 4, fig:sum-of-lines. Two lines U and W through 0 in R^3 and their sum U + W, a plane.

U is the line of u = (1.2, 0, 0.4) and W the line of w = (0.2, 1, 0.5). Each sum of a point of U and a point of W
lies in the plane they span, and each point of that plane is such a sum, so U + W is the plane. The two lines meet
only at 0. The method: the program checks that u + w and 2u - w lie in the plane (a zero determinant with u, w).
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

U, W = np.array([1.2, 0.0, 0.4]), np.array([0.2, 1.0, 0.5])
for p in (U + W, 2 * U - W):
    assert abs(np.linalg.det(np.array([U, W, p]))) < 1e-12
assert np.linalg.norm(np.cross(U, W)) > 0.5
O = np.zeros(3)
LO, HI = -1.6, 2.0
VIEW = (-60, 24)

ALT = ("Two lines through the origin in space, U and W, drawn in colour, and the plane that holds both, light. "
       "An arrow u on U and an arrow w on W add to the arrow u + w in the plane.")


@figure("a1-sum-of-lines", size=(WIDE, 2.4), view=VIEW, alt=ALT)
def sum_of_lines(c):
    c.polygon3([s * U + t * W for s, t in [(LO, LO), (HI, LO), (HI, HI), (LO, HI)]], k=0.9, edge="muted")
    c.segment3(LO * U, HI * U, color="accent", width=style.CURVE)
    c.segment3(LO * W, HI * W, color="accent", width=style.CURVE)
    c.segment3(U, U + W, color="muted", width=0.5, dash="dashed")
    c.segment3(W, U + W, color="muted", width=0.5, dash="dashed")
    c.arrow3(O, U, label=r"\mathbf{u}", pos="below")
    c.arrow3(O, W, label=r"\mathbf{w}", pos="left")
    c.arrow3(O, U + W, label=r"\mathbf{u}+\mathbf{w}", pos="above right")
    c.label(HI * U, "U", pos="right", color="accent")
    c.label(HI * W, "W", pos="above", color="accent")
    c.label(LO * U + HI * W, "U + W", pos="left", color="muted")

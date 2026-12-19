"""A2, Chapter 3, fig:dual-hyperplanes-meet. The solution set of two equations as the meet of two kernels.

The equations x - z = 0 and y - z = 0 say phi_1(v) = 0 and phi_2(v) = 0 for the functionals phi_1 = x - z and
phi_2 = y - z on R^3. Each kernel is a plane through the origin, a hyperplane, and the solution set is the line where
the planes meet, the span of (1, 1, 1). The program checks that the planes contain the line, and that phi_1 and phi_2
are independent, so the solution set has dimension 3 - 2 = 1.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

P1 = np.array([1.0, 0.0, -1.0])
P2 = np.array([0.0, 1.0, -1.0])
W = np.array([1.0, 1.0, 1.0])
assert P1 @ W == 0 and P2 @ W == 0
assert np.linalg.matrix_rank(np.vstack([P1, P2])) == 2
# ker phi_1 is spanned by w and (0, 1, 0); ker phi_2 by w and (1, 0, 0).
U1, U2 = np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0])
assert P1 @ U1 == 0 and P2 @ U2 == 0
WN = W / np.linalg.norm(W)
S = 1.0


def patch(u, v):
    return [S * (-u - v), S * (u - v), S * (u + v), S * (-u + v)]


ALT = ("Two planes through the origin in space, the kernels of phi 1 = x - z and phi 2 = y - z, each in its own "
       "colour. They meet in a line through the origin along (1, 1, 1), drawn in black and labelled as the solution "
       "set of the two equations.")


@figure("a2-dual-hyperplanes-meet", size=(WIDE, 2.6), view=(-112, 18), alt=ALT)
def meet(c):
    c.axes3(length=1.4)
    c.polygon3(patch(WN, U1), fill="series1", k=0.86, edge="series1")
    c.polygon3(patch(WN, U2), fill="series2", k=0.86, edge="series2")
    c.segment3(-1.3 * W, 1.3 * W, color="ink", width=style.VECTOR)
    c.label(1.3 * W, r"\ker \varphi_1 \cap \ker \varphi_2", pos="right", size="footnotesize")
    c.label(S * (-U1 - WN), r"x = z", pos="below", color="series1", size="footnotesize")
    c.label(S * (U2 - WN), r"y = z", pos="below", color="series2", size="footnotesize")

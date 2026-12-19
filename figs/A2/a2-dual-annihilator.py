"""A2, Chapter 3, fig:dual-annihilator. A line in R^3 and the plane of the functionals that vanish on it.

L is the span of w = (1, 1, 1) in V = R^3. A functional a x + b y + c z vanishes on L exactly when a + b + c = 0, so
its coefficient rows (a, b, c) fill a plane L^0 in V^*. Panel (a) draws L in V with the kernels of phi_1 = x - y and
phi_2 = y - z, two planes through L. Panel (b) draws L^0 in V^*, in the coordinates (a, b, c), with the points
phi_1 = (1, -1, 0) and phi_2 = (0, 1, -1). The program checks that phi_1 and phi_2 vanish on w, that they span L^0,
and that dim L + dim L^0 = 3.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.space import Camera

W = np.array([1.0, 1.0, 1.0])
P1 = np.array([1.0, -1.0, 0.0])
P2 = np.array([0.0, 1.0, -1.0])
assert P1 @ W == 0 and P2 @ W == 0
assert np.linalg.matrix_rank(np.vstack([P1, P2])) == 2
assert 1 + np.linalg.matrix_rank(np.vstack([P1, P2])) == 3
H = 1.2


def kernel_patch(u, v, s=H):
    """The square patch with corners +-s u +- s v of the plane spanned by u and v."""
    return [s * (-u - v), s * (u - v), s * (u + v), s * (-u + v)]


# Kernel of x - y is spanned by w and (0, 0, 1); kernel of y - z is spanned by w and (1, 0, 0).
U1, U2 = np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0])
assert P1 @ U1 == 0 and P2 @ U2 == 0
# L^0 is spanned by P1 and P2.
WN = W / np.linalg.norm(W)

ALT = ("Two panels in space. Panel (a), the space V: a line L through the origin along (1, 1, 1), and two planes "
       "through L, the kernels of phi 1 = x - y and phi 2 = y - z. Panel (b), the dual space V star with "
       "coordinates a, b, c: the plane L zero of the functionals that vanish on L, a + b + c = 0, with the two "
       "points phi 1 = (1, -1, 0) and phi 2 = (0, 1, -1) marked in it.")


@figure("a2-dual-annihilator", size=(FULL, 2.6), panels=2, view=(-55, 18), alt=ALT)
def annihilator(a, b):
    a.axes3(length=1.5, labels=("x", "y", "z"))
    a.polygon3(kernel_patch(WN, U1, 0.9), fill="series1", k=0.86, edge="series1")
    a.polygon3(kernel_patch(WN, U2, 0.9), fill="series2", k=0.86, edge="series2")
    a.segment3(-1.5 * W, 1.5 * W, color="ink", width=style.VECTOR)
    a.label(1.5 * W, "L", pos="right")
    a.label(0.9 * (WN + U1), r"\ker \varphi_1", pos="above", color="series1", size="footnotesize")
    a.label(0.9 * (WN + U2), r"\ker \varphi_2", pos="right", color="series2", size="footnotesize")
    a.caption = r"$V$ with the line $L$"
    b.camera = Camera(30, 30)  # look at L^0 from the side of its normal (1, 1, 1)
    b.axes3(length=1.9, labels=("a", "b", "c"))
    e1 = P1 / np.linalg.norm(P1)
    e2 = P2 - (P2 @ e1) * e1
    e2 = e2 / np.linalg.norm(e2)
    b.polygon3(kernel_patch(e1, e2, 1.5), fill="muted", k=0.86, edge="muted")
    b.point(P1, label=r"\varphi_1", pos="right", color="series1")
    b.point(P2, label=r"\varphi_2", pos="above", color="series2")
    b.point((0, 0, 0), color="ink", r=1.4)
    b.label(1.5 * (e1 - e2), "L^0", pos="below right", gap=5)
    b.caption = r"$V^{*}$ with the plane $L^0$"

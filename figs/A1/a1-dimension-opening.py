"""A1, Chapter 5, fig:dimension-opening. Three arrows in R^3 that span a plane, and three that span the space.

u = (1.2, 0, 0.3) and v = (0.2, 1, 0.4) span a plane W with normal N = u x v. (a) w = u - 0.8 v lies in W, so u, v,
w span only W. (b) w = (0.1, 0.3, 1.3) points out of W, and u, v, w span R^3; the dashed segment drops w to W along
N. The method: the program checks N . w = 0 in (a), det[u v w] != 0 in (b), and finds the foot of w on W.
"""

import numpy as np

from mhb.figlib import FULL, figure

U, V = np.array([1.2, 0.0, 0.3]), np.array([0.2, 1.0, 0.4])
N = np.cross(U, V)
WA = U - 0.8 * V
WB = np.array([0.1, 0.3, 1.3])
assert abs(N @ WA) < 1e-12 and abs(np.linalg.det(np.array([U, V, WA]))) < 1e-12
assert abs(np.linalg.det(np.array([U, V, WB]))) > 1.0
FOOT = WB - (WB @ N) / (N @ N) * N
assert abs(FOOT @ N) < 1e-12
O = np.zeros(3)
VIEW = (-60, 20)
PLANE = [s * U + t * V for s, t in [(-0.7, -1.1), (1.5, -1.1), (1.5, 1.4), (-0.7, 1.4)]]

ALT = ("Two panels in space. Left: a tilted plane holds three arrows u, v and w, so they span only the plane. "
       "Right: the same plane holds u and v, and a third arrow w stands out of it, so the three span all of space.")


@figure("a1-dimension-opening", size=(FULL, 2.2), panels=2, view=VIEW, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.axes3((1.8, 1.8, 1.7))
        c.polygon3(PLANE, k=0.88, edge="accent")
        c.arrow3(O, U, label=r"\mathbf{u}", pos="below right")
        c.arrow3(O, V, label=r"\mathbf{v}", pos="above left")
    a.arrow3(O, WA, color="accent", width=1.2, label=r"\mathbf{w}", pos="right")
    a.caption = r"$\mathbf{w}$ in the plane: a plane"
    b.segment3(WB, FOOT, color="muted", width=0.5, dash="dashed")
    b.point(FOOT, r=1.2)
    b.arrow3(O, WB, color="accent", width=1.2, label=r"\mathbf{w}", pos="above right")
    b.caption = r"$\mathbf{w}$ off the plane: all of $\mathbb{R}^3$"

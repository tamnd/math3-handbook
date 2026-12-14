"""A1, Chapter 5, fig:exchange-step. One step of Steinitz's exchange.

w1 = (1.2, 0, 0.3) and w2 = (0.2, 1, 0.4) span the plane W. The vector u = w1 + w2 lies in W, with weight 1 on w1.
(a) w1, w2 and u in W. (b) u takes the place of w1: u and w2 span the same plane, and w1 = u - w2 is shown dashed.
The method: the program checks that u is in W (zero determinant) and that u, w2 are independent (cross product not
zero), so they span W too.
"""

import numpy as np

from mhb.figlib import FULL, figure

W1, W2 = np.array([1.2, 0.0, 0.3]), np.array([0.2, 1.0, 0.4])
U = W1 + W2
assert abs(np.linalg.det(np.array([W1, W2, U]))) < 1e-12
assert np.linalg.norm(np.cross(U, W2)) > 0.5
assert np.allclose(U - W2, W1)
O = np.zeros(3)
VIEW = (-60, 22)
PLANE = [s * W1 + t * W2 for s, t in [(-0.5, -0.5), (1.6, -0.5), (1.6, 1.5), (-0.5, 1.5)]]

ALT = ("Two panels showing the same tilted plane W. Left: arrows w1 and w2 in the plane and their sum u. "
       "Right: w1 is now dashed, and the arrows u and w2 remain; they span the same plane.")


@figure("a1-exchange-step", size=(FULL, 2.1), panels=2, view=VIEW, alt=ALT)
def exchange(a, b):
    for c in (a, b):
        c.polygon3(PLANE, k=0.88, edge="accent")
        c.label(1.6 * W1 + 1.5 * W2, "W", pos="right", color="accent")
        c.arrow3(O, W2, label=r"\mathbf{w}_2", pos="left")
    a.arrow3(O, W1, label=r"\mathbf{w}_1", pos="below")
    a.segment3(W1, U, color="muted", width=0.5, dash="dashed")
    a.segment3(W2, U, color="muted", width=0.5, dash="dashed")
    a.arrow3(O, U, color="accent", width=1.2, label=r"\mathbf{u}", pos="above")
    a.caption = r"$\mathbf{u} = \mathbf{w}_1 + \mathbf{w}_2$"
    b.segment3(O, W1, color="muted", width=0.6, dash="dashed")
    b.label(W1, r"\mathbf{w}_1", pos="below", color="muted")
    b.arrow3(O, U, color="accent", width=1.2, label=r"\mathbf{u}", pos="above")
    b.caption = r"$\mathbf{u}$ in place of $\mathbf{w}_1$"

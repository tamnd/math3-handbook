"""A1, Chapter 5, fig:dependent-planar. Three vectors of R^2 are dependent: w = 2u - v.

u = (1.5, 0.5), v = (0.5, 1.5) and w = (2.5, -0.5). The dashed path goes from 0 to 2u and then adds -v, and ends at
the tip of w. The method: the program checks 2u - v - w = 0 and that u, v are independent (det != 0).
"""

import numpy as np

from mhb.figlib import figure, style

U, V = np.array([1.5, 0.5]), np.array([0.5, 1.5])
W = 2 * U - V
assert np.allclose(W, [2.5, -0.5]) and np.allclose(2 * U - V - W, 0)
assert abs(np.linalg.det(np.array([U, V]))) > 1
O = np.zeros(2)

ALT = ("Three arrows from the origin in the plane, u, v and w. A dashed path runs along u to twice u and then "
       "back along minus v, and it ends at the tip of w.")


@figure("a1-dependent-planar", size=(2.9, 2.0), alt=ALT)
def dependent(c):
    c.view(-0.6, 3.5, -0.9, 1.9)
    c.segment((-0.6, 0), (3.5, 0), color="muted", width=style.AXIS)
    c.segment((0, -0.9), (0, 1.9), color="muted", width=style.AXIS)
    c.helper(U, 2 * U)
    c.arrow(2 * U, W, color="muted", width=style.CTRL, dash="dashed", label=r"-\mathbf{v}", pos="right", at=0.5)
    c.point(2 * U, r"2\mathbf{u}", pos="above", r=1.2)
    c.arrow(O, U, label=r"\mathbf{u}", pos="above left", at=0.6)
    c.arrow(O, V, label=r"\mathbf{v}", pos="left")
    c.arrow(O, W, color="accent", width=style.CURVE, label=r"\mathbf{w} = 2\mathbf{u} - \mathbf{v}", pos="below")
    c.point(O, "0", pos="below left")

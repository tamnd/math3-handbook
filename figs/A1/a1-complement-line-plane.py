"""A1, Chapter 10, fig:complement-line-plane. A line L in space and its orthogonal complement, the plane L-perp.

The method: L is spanned by n = (1, 2, 2) and L-perp is the plane x + 2y + 2z = 0. The program checks that u =
(2, -2, 1) and w = (2, 1, -2) are orthogonal, lie in the plane, and with n form an orthogonal basis of R^3. It splits
v = (3, 3, 0) as v = (v.n / n.n) n + (v - that) and checks that the two pieces are n = (1, 2, 2) and w = (2, 1, -2).
The picture is drawn after the rotation frame(u, w), which lays the plane flat and keeps every right angle.
"""

import numpy as np
from c10kit import frame, patch, right_angle3

from mhb.figlib import WIDE, figure

N = np.array([1, 2, 2])
U, W = np.array([2, -2, 1]), np.array([2, 1, -2])
assert N @ U == 0 and N @ W == 0 and U @ W == 0
V = np.array([3, 3, 0])
VL = (V @ N) / (N @ N) * N
VW = V - VL
assert np.allclose(VL, N) and np.allclose(VW, W) and abs(VL @ VW) < 1e-12
O = np.zeros(3)
F = frame(U, W)
assert np.allclose(F(N), (0, 0, 3))                    # the line stands straight up from the floor
PATCH = patch(U, W, O + 0.6 * W, half=(2.6, 2.4))
VIEW = (-60, 22)
ALT = ("A horizontal plane through the origin, the complement of a line L that stands up from it at a right angle. "
       "An arrow v = (3, 3, 0) leaves the origin above the plane. Dashed lines split it into a piece (1, 2, 2) along "
       "L and a piece (2, 1, -2) in the plane.")


@figure("a1-complement-line-plane", size=(WIDE, 2.7), view=VIEW, alt=ALT)
def complement(c):
    c.polygon3([F(q) for q in PATCH], k=0.88, edge="muted")
    c.label(F(PATCH[1]), r"L^{\perp}", pos="right", color="accent")
    c.segment3(F(O), F(1.45 * N), color="muted", width=0.5)
    c.label(F(1.45 * N), "L", pos="above", color="muted")
    c.segment3(F(VL), F(V), color="muted", width=0.4, dash="dashed")
    c.segment3(F(VW), F(V), color="muted", width=0.4, dash="dashed")
    c.arrow3(F(O), F(VL), color="accent", width=1.2, label=r"(1, 2, 2)", pos="left")
    c.arrow3(F(O), F(VW), color="accent", width=1.2, label=r"(2, 1, -2)", pos="below right")
    c.arrow3(F(O), F(V), label=r"\mathbf{v} = (3, 3, 0)", pos="right")
    right_angle3(c, F(O), F(VL), F(VW), s=0.3)
    c.point(F(O), "0", pos="below left")

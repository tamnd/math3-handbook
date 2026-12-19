"""A1, Chapter 8, fig:eigenspace-plane. The two eigenspaces of B = [[2, 1, 1], [1, 2, 1], [1, 1, 2]].

E_1 is the plane x + y + z = 0 (tinted, spanned by the unit vectors (1, -1, 0)/sqrt 2 and (1, 1, -2)/sqrt 6), E_4 the
line through (1, 1, 1). The arrows are u = (1, 0, -1) in the plane, with B u = u, and w = (1, 1, 1)/2 with
B w = 4 w = (2, 2, 2). The method: the program asserts the eigen equations and that u lies in the plane.
"""

import numpy as np

from mhb.figlib import figure, style, tint

B = np.array([[2.0, 1.0, 1.0], [1.0, 2.0, 1.0], [1.0, 1.0, 2.0]])
E1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)
E2 = np.array([1.0, 1.0, -2.0]) / np.sqrt(6)
U, W, ONE = np.array([1.0, 0.0, -1.0]), np.array([0.5, 0.5, 0.5]), np.ones(3)
assert np.allclose(B @ E1, E1) and np.allclose(B @ E2, E2) and np.allclose(B @ U, U) and ONE @ U == 0
assert np.allclose(B @ W, 4 * W)
O = np.zeros(3)
R = 1.6
CORNERS = [s * E1 + t * E2 for s, t in ((-R, -R), (R, -R), (R, R), (-R, R))]
ALT = ("A tinted plane through the origin in space and a line through the origin that crosses it. An arrow lies in "
       "the plane; a short arrow along the line and a long arrow, four times as long, along the same line.")


@figure("a1-eigenspace-plane", size=(3.4, 3.0), view=(10, 15), alt=ALT)
def eigenspace(c):
    c.polygon3(CORNERS, k=0.86, edge="accent")
    for k in (-1, 0, 1):
        c.segment3(k * E1 - R * E2, k * E1 + R * E2, color=tint("accent", 0.6), width=style.GRID)
        c.segment3(-R * E1 + k * E2, R * E1 + k * E2, color=tint("accent", 0.6), width=style.GRID)
    c.segment3(-0.9 * ONE, O, color="ink", width=style.CTRL, dash="dashed")
    c.segment3(O, 2.6 * ONE, color="ink", width=style.CTRL)
    c.arrow3(O, 4 * W, color="ink", width=style.VECTOR, label=r"B\mathbf{w} = 4\mathbf{w}", pos="right")
    c.arrow3(O, W, color="accent", width=style.CURVE, label=r"\mathbf{w}", pos="left")
    c.arrow3(O, U, color="accent", width=style.CURVE, label=r"\mathbf{u} = B\mathbf{u}", pos="below")
    c.label(R * E1 + R * E2, r"E_1", pos="below right", color="accent")
    c.label(2.6 * ONE, r"E_4", pos="above")

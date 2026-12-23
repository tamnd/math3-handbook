"""A1, Chapter 7, fig:parallelepiped. The parallelepiped on u, v, w and its volume, base times height.

The method: the program computes v x w = (3, -1.5, -0.5) and u . (v x w) = 6, the base area |u x v| = 4 and the
height of w over the base, 1.5, and checks 4 * 1.5 = 6. With the camera of the figure it finds the edges whose two
faces turn away from the eye and draws them dotted, in grey.
"""

import numpy as np
from c7kit import box

from mhb.figlib import figure

U, V, W = np.array([2, 0, 0]), np.array([1, 2, 0]), np.array([0.5, 0.5, 1.5])
assert np.allclose(np.cross(V, W), (3, -1.5, -0.5)) and U @ np.cross(V, W) == 6
assert np.linalg.norm(np.cross(U, V)) == 4 and np.cross(U, V) @ W / 4 == 1.5
VIEW = (-62, 20)
FOOT = np.array([W[0], W[1], 0])


ALT = ("A slanted box on arrows u, v and w from one corner. The base on u and v is shaded and marked 4. A dashed "
       "segment marked 1.5 drops from the tip of w to the base. The hidden edges are dotted.")


@figure("a1-parallelepiped", size=(2.65, 2.4), view=VIEW, alt=ALT)
def parallelepiped(c):
    base = [np.zeros(3), U, U + V, V]
    c.polygon3(base, k=0.85, opacity=0.85, edge=None)
    cs, hid = box(c, U, V, W, VIEW)
    assert len(hid) == 3              # three edges at one corner are hidden
    c.segment3(W, FOOT, color="accent", width=0.8, dash="densely dashed")
    c.label((W + FOOT) / 2, "1.5", pos="right", color="accent")
    c.label(0.75 * U + 0.75 * V, "4", pos="center", color="accent")
    for X, name, where in [(U, "u", "below"), (V, "v", "right"), (W, "w", "left")]:
        c.arrow3((0, 0, 0), X, label=rf"\mathbf{{{name}}}", pos=where)

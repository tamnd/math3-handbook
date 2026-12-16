"""F4, Chapter 9, fig:fla-basis-extension. The extension of a basis of the kernel of T3 to a basis of R^3.

The kernel of T3 is the plane x + y = 0 with the basis k1 = (1, -1, 0), k2 = (0, 0, 1). The new vector v1 = (1, 0, 0)
lies off the plane, and the line C that it spans is a complement: it meets the plane only at 0. The method: the
program checks that k1 and k2 lie in the kernel, that det[k1 k2 v1] is not zero, so the three form a basis, and that
v1 is not in the plane.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[1, 1, 0], [2, 2, 0]])
K1, K2, V1 = np.array([1, -1, 0]), np.array([0, 0, 1]), np.array([1, 0, 0])
assert not (A @ K1).any() and not (A @ K2).any()
assert abs(np.linalg.det(np.array([K1, K2, V1]))) > 0.5
assert (A @ V1).any()
O = np.zeros(3)
PLANE = [s * K1 + t * K2 for s, t in [(-1.4, -1.0), (1.4, -1.0), (1.4, 1.5), (-1.4, 1.5)]]
VIEW = (70, 18)

ALT = ("Axes in space and a vertical plane through the origin, the kernel x + y = 0. Two arrows in the plane, k1 = "
       "(1, -1, 0) and k2 = (0, 0, 1). A third arrow v1 = (1, 0, 0) points out of the plane, along a dashed line C "
       "through the origin, which meets the plane only at the origin.")


@figure("f4-fla-basis-extension", size=(WIDE, 2.5), view=VIEW, alt=ALT)
def basis_extension(c):
    c.axes3((1.6, 1.6, 1.8))
    c.polygon3(PLANE, k=0.85, edge="accent")
    c.label(PLANE[2], r"\ker T", pos="above", color="accent")
    c.segment3(-1.8 * V1, 2.2 * V1, color="ink", width=0.6, dash="dashed")
    c.label(2.2 * V1, "C", pos="below", color="ink")
    c.arrow3(O, K1, color="accent", width=1.2, label=r"\mathbf{k}_1", pos="above")
    c.arrow3(O, K2, color="accent", width=1.2, label=r"\mathbf{k}_2", pos="left")
    c.arrow3(O, V1, color="ink", width=1.2, label=r"\mathbf{v}_1", pos="above left")
    c.point(O, r"\mathbf{0}", pos="below right")

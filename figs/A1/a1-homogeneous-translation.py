"""A1, Chapter 6, fig:homogeneous-translation. A translation of the plane as a linear map of space.

The point (x, y) of the plane sits at (x, y, 1). The shear with the matrix [[1, 0, a], [0, 1, b], [0, 0, 1]], here
with (a, b) = (1.2, 0.6), keeps the origin and the plane z = 0, and slides the plane z = 1 by (a, b). The method: the
program applies the matrix to the corners of the unit square on z = 1 and to the point (0, 0, 1), checks that the
plane z = 0 is fixed and that each corner moves by (a, b, 0), and draws the image of the z-axis, a line through the
origin, to show that the map is linear.
"""

import numpy as np

from mhb.figlib import figure, style

AB = np.array([1.2, 0.6])
M = np.array([[1, 0, AB[0]], [0, 1, AB[1]], [0, 0, 1]])
SQ = [np.array(p, float) for p in ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))]
IMG = [M @ p for p in SQ]
assert all(np.allclose(q - p, (*AB, 0)) for p, q in zip(SQ, IMG, strict=True))
assert all(np.allclose(M @ p, p) for p in ((1, 0, 0), (0, 1, 0), (2, -1, 0)))     # z = 0 stays
VIEW = (-60, 20)
LIFT = np.array([0, 0, 0.004])        # the squares sit a hair above the plane z = 1, so that it does not hide them


def patch(z, x0, x1, y0, y1):
    return [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]


ALT = ("Two level planes, z = 0 with the axes below and z = 1 above. On z = 1, a dashed unit square sits above the "
       "origin and a solid copy is moved; an arrow labelled (a, b) joins matching corners. A dashed line from the "
       "origin passes through a dot at the moved corner.")


@figure("a1-homogeneous-translation", size=(3.6, 2.6), view=VIEW, alt=ALT)
def homogeneous(c):
    c.polygon3(patch(0, -0.6, 2.6, -0.6, 2.0), fill="muted", k=0.9, opacity=0.6)
    c.polygon3(patch(1, -0.6, 2.6, -0.6, 2.0), k=0.9, opacity=0.6)
    c.axes3(length=(2.8, 2.2, 1.6), labels=("x", "y", "z"))
    c.segment3((0, 0, 0), 1.45 * (M @ np.array((0, 0, 1.0))), color="accent", width=style.VECTOR, dash="dashed")
    for i in range(4):
        c.segment3(SQ[i] + LIFT, SQ[(i + 1) % 4] + LIFT, color="muted", width=style.CTRL, dash="dashed")
        c.segment3(IMG[i] + LIFT, IMG[(i + 1) % 4] + LIFT, color="accent", width=style.CURVE)
    c.arrow3(SQ[1] + LIFT, IMG[1] + LIFT, color="ink", label="(a, b)", pos="below")
    c.point(IMG[0], color="accent")
    c.label((2.6, 2.0, 1), "z = 1", pos="right")
    c.label((2.6, 2.0, 0), "z = 0", pos="right", color="muted")

"""F4, Chapter 9, fig:fla-kernel-image. The kernel and the image of T(x, y, z) = (x + y, 2x + 2y).

Left, in space: the plane x + y = 0, which is the kernel, with the vector (1, -1, 5) in it, and the point (1, 0, 0)
off it. Right, in the plane R^2 (drawn beside the space, shifted by OFF): the line through (1, 2), which is the
image, and the point T(1, 0, 0) = (1, 2). The method: the program applies the matrix [[1, 1, 0], [2, 2, 0]] to the
vectors it draws and checks that the kernel vectors go to 0 and that (1, 0, 0) goes to (1, 2).
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1, 1, 0], [2, 2, 0]])
K1, K2 = np.array([1, -1, 0]), np.array([0, 0, 1])
V = np.array([1, -1, 5])
E = np.array([1, 0, 0])
assert not (A @ K1).any() and not (A @ K2).any() and not (A @ V).any()
assert (A @ E == [1, 2]).all()
O = np.zeros(3)
PLANE = [s * K1 + t * K2 for s, t in [(-1.5, -0.8), (1.5, -0.8), (1.5, 5.6), (-1.5, 5.6)]]
OFF = np.array([4.6, 1.6])        # the origin of the plane R^2 on the page
VIEW = (20, 18)

ALT = ("Left: three axes in space and a vertical plane through the origin, the kernel x + y = 0. An arrow from the "
       "origin to (1, -1, 5) lies in the plane. The point (1, 0, 0) is marked off the plane. Right: axes of the plane "
       "with a line through the origin and (1, 2), the image, and the point (1, 2) marked T(1, 0, 0).")


@figure("f4-fla-kernel-image", size=(FULL, 3.0), view=VIEW, alt=ALT)
def kernel_image(c):
    c.axes3((1.8, 1.6, 6.0))
    c.polygon3(PLANE, k=0.85, edge="accent")
    c.arrow3(O, V, color="accent", width=1.2, label=r"(1, -1, 5)", pos="right")
    c.label(PLANE[2], r"\ker T", pos="above", color="accent")
    c.point(E, r"(1, 0, 0)", pos="below")
    ax = OFF
    c.arrow(ax + (-1.3, 0), ax + (1.8, 0), color="muted", width=0.5)
    c.arrow(ax + (0, -2.6), ax + (0, 3.4), color="muted", width=0.5)
    c.segment(ax + (-1.2, -2.4), ax + (1.55, 3.1), color="accent", width=1.2)
    c.label(ax + (1.55, 3.1), r"\operatorname{im} T", pos="right", color="accent")
    c.point(ax + (1, 2), r"T(1, 0, 0) = (1, 2)", pos="right")
    c.point(ax, r"\mathbf{0}", pos="below right")

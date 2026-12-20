"""F4, Chapter 9, fig:fla-images-basis. The map T3 restricted to the complement C of its kernel.

Left, in space: the kernel, the plane x + y = 0, and the line C through v1 = (1, 0, 0). Right, in the plane R^2 (drawn
beside the space, shifted by OFF): the image, the line through T v1 = (1, 2). The points 1 v1, 2 v1 and -1 v1 of C go
to the points 1, 2 and -1 times (1, 2) of the image, one to one. The method: the program applies the matrix of T3 to
the marked points of C and checks the images, and checks that the kernel vectors go to 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1, 1, 0], [2, 2, 0]])
K1, K2, V1 = np.array([1, -1, 0]), np.array([0, 0, 1]), np.array([1, 0, 0])
assert not (A @ K1).any() and not (A @ K2).any()
W1 = A @ V1
assert (W1 == [1, 2]).all()
TS = [-1, 1, 2]
for t in TS:
    assert (A @ (t * V1) == t * W1).all()
O = np.zeros(3)
PLANE = [s * K1 + t * K2 for s, t in [(-1.4, -1.0), (1.4, -1.0), (1.4, 1.5), (-1.4, 1.5)]]
OFF = np.array([3.4, 0.2])
S2 = 0.55                         # the scale of the plane R^2 on the page
VIEW = (70, 18)

ALT = ("Left: axes in space, a vertical plane through the origin, the kernel, and a line C through the origin and "
       "v1 = (1, 0, 0), with points marked at -1, 1 and 2 times v1. Right: axes of the plane and the line through the "
       "origin and (1, 2), the image, with points marked at -1, 1 and 2 times (1, 2). The kernel goes to the origin.")


@figure("f4-fla-images-basis", size=(FULL, 2.6), view=VIEW, alt=ALT)
def images_basis(c):
    c.axes3((1.6, 1.6, 1.8))
    c.polygon3(PLANE, k=0.85, edge="accent")
    c.label(PLANE[2], r"\ker T", pos="above", color="accent")
    c.segment3(-1.6 * V1, 2.6 * V1, color="ink", width=1.0)
    c.label(2.6 * V1, "C", pos="below")
    for t in TS:
        c.point(t * V1, r"%s\mathbf{v}_1" % {1: "", -1: "-", 2: "2"}[t], pos="above left" if t == 2 else "above")
    ax = OFF
    c.arrow(ax + S2 * np.array([-1.5, 0]), ax + S2 * np.array([2.6, 0]), color="muted", width=0.5)
    c.arrow(ax + S2 * np.array([0, -2.8]), ax + S2 * np.array([0, 4.8]), color="muted", width=0.5)
    c.segment(ax - 1.3 * S2 * W1, ax + 2.3 * S2 * W1, color="ink", width=1.0)
    c.label(ax + 2.3 * S2 * W1, r"\operatorname{im} T", pos="right")
    for t in TS:
        c.point(ax + t * S2 * W1, r"%s(1, 2)" % {1: "", -1: "-", 2: "2"}[t], pos="left" if t == -1 else "right")
    c.point(ax, r"\mathbf{0}", pos="below right", color="accent")

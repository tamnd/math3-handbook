"""C17, Chapter 9, fig:cdfr-closed. The ray ker A cap L and the image A(L), which is not closed.

L is the Lorentz cone x_3 >= (x_1^2 + x_2^2)^{1/2} and A x = (x_3 - x_1, x_2). The kernel of A is the line through
(1, 0, 1); it meets L in the ray of the points (t, 0, t) with t >= 0, on the boundary of L. The points
x(s) = (s, 1, (s^2 + 1)^{1/2}) of L have the images (sqrt(s^2 + 1) - s, 1), which tend to (0, 1) as s grows, while
(0, 1) is not in A(L). The program checks these facts, and that each (u, v) with u > 0 is an image. Hidden lines of
the cone are dashed.
"""

import math

import numpy as np

from _cdfr import Sketch, hull
from mhb.figlib import FULL, figure

H = 1.8


def in_l(x):
    return x[2] >= math.hypot(x[0], x[1]) - 1e-12


def amap(x):
    return np.array([x[2] - x[0], x[1]])


for u in (0.05, 0.5, 2.0):
    for v in (-3.0, 0.0, 1.0, 4.0):
        s = max(0.0, (v * v - u * u) / (2 * u))
        x = np.array([s, v, s + u])
        assert in_l(x) and np.allclose(amap(x), [u, v])
assert np.allclose(amap([1.0, 0.0, 1.0]), 0) and in_l([1.0, 0.0, 1.0]) and not in_l([-1.0, 0.0, -1.0])
assert in_l([1.0, 0.0, 1.0]) and not in_l([1.0, 1e-3, 1.0])   # u = 0 forces x_3 = x_1 and so x_2 = 0
SS = (0.0, 0.5, 1.0, 1.4)
XS = [np.array([s, 1.0, math.sqrt(s * s + 1)]) for s in SS]
IMG = [tuple(amap(x)) for x in XS]
assert all(in_l(x) and x[2] <= H for x in XS)
assert all(IMG[i][0] > IMG[i + 1][0] > 0 for i in range(len(IMG) - 1))


def inside(q):
    return q[2] > math.hypot(q[0], q[1]) + 1e-6 and q[2] < H - 1e-6


SK = Sketch(30, 20, inside, target=(0.0, 0.0, 0.9))
assert SK.faces_eye(np.array([0.0, 0.0, 1.0]))
assert all(SK.visible(x) for x in XS) and all(SK.visible((t, 0, t)) for t in (0.3, 1.0, 1.7))
RIM = [(H * math.cos(t), H * math.sin(t), H) for t in np.linspace(0, 2 * math.pi, 181)]
ALT = ("Two panels. Left: an upright circular cone with its tip at the origin and a tinted top, in a view from "
       "above, with axes x_1, x_2, x_3; hidden parts of the axes are dashed. A thick line on the surface from the tip "
       "is the ray ker A cap L, and its dashed continuation below the tip is the rest of the line ker A. Four dots on "
       "the surface mark points x(s). Right: the image in the plane, the shaded half plane to the right of the "
       "vertical axis, which is dashed except for the origin, a filled dot. The point (0, 1) is a hollow dot, and "
       "four dots on the line at height 1 come closer to it.")


@figure("c17-cdfr-closed", size=(FULL, 2.4), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def closed(left, right):
    P = SK.P
    left.region(hull([P(p) for p in RIM] + [P((0, 0, 0))]), color="accent", k=0.85)
    left.region([P(p) for p in RIM], color="accent", k=0.72)
    left.path([P(p) for p in RIM], color="ink", width=0.6)
    for k, lab in ((0, "x_1"), (1, "x_2"), (2, "x_3")):
        e = np.zeros(3)
        e[k] = 2.75 if k == 2 else 1.9
        SK.segment(left, (0, 0, 0), 0.95 * e, color="muted", width=0.5, hidden=0.4)
        left.arrow(P(0.95 * e), P(e), color="muted", width=0.5)
        left.label(P(e), lab, pos=("below", "right", "above")[k], gap=2)
    left.segment(P((-0.8, 0, -0.8)), P((0, 0, 0)), color="accent", width=0.8, dash="dashed")
    SK.segment(left, (0, 0, 0), (H, 0, H), color="accent", width=1.6, hidden=0.8)
    left.label(P((0.75 * H, 0, 0.75 * H)), r"\ker A \cap L", pos="below right", gap=3, color="accent", halo=True)
    for x in XS:
        left.point(P(x), r=1.3)
    left.label(P(XS[0]), "x(s)", pos="right", gap=4)
    left.point(P((0, 0, 0)), r=1.4)
    left.caption = r"the cone $L$ and the ray $\ker A \cap L$"
    right.view(-0.9, 2.1, -1.3, 1.7)
    right.region([(0, -1.3), (2.1, -1.3), (2.1, 1.7), (0, 1.7)], color="accent")
    right.segment((0, -1.3), (0, 1.7), color="ink", width=0.7, dash="dashed")
    right.arrow((-0.9, 0), (2.05, 0), color="muted", width=0.4)
    right.label((2.05, 0), "u", pos="below", gap=3)
    right.label((0, 1.52), "v", pos="right", gap=3)
    for q in IMG:
        right.point(q, r=1.3, color="accent")
    right.point((0, 1), r=1.7, hollow=True)
    right.label((0, 1), "(0, 1)", pos="left", gap=3)
    right.point((0, 0), r=1.7)
    right.label((0, 0), "0", pos="below left", gap=3)
    right.label((1.3, -0.7), "A(L)", pos="center")
    right.caption = r"the image $A(L)$"

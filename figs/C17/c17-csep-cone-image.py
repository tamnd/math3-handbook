"""C17, Chapter 1, fig:csep-cone-image. A closed cone whose linear image is not closed.

L is the Lorentz cone x_3 >= (x_1^2 + x_2^2)^{1/2} in R^3, and T(x) = (x_3 - x_1, x_2). For u > 0 and each v the
point x = (s, v, s + u) with 2 s u >= v^2 - u^2 is in L and has T x = (u, v); for u = 0 the condition x_3 = x_1 forces
x_2 = 0. So T(L) is the open half-plane u > 0 with the point 0, and (0, 1) is in the closure but not in T(L). The
points x(s) = (s, 1, (s^2 + 1)^{1/2}) of L have the images (sqrt(s^2 + 1) - s, 1), which tend to (0, 1). The program
checks these facts and draws the cone in an oblique view.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def in_k(x):
    return x[2] >= math.hypot(x[0], x[1]) - 1e-12


def a(x):
    return np.array([x[2] - x[0], x[1]])


for u in (0.05, 0.5, 2.0):
    for v in (-3.0, -0.5, 0.0, 1.0, 4.0):
        s = max(0.0, (v * v - u * u) / (2 * u))
        x = np.array([s, v, s + u])
        assert in_k(x) and np.allclose(a(x), [u, v])
SS = (0.0, 0.75, 2.0, 5.0)
IMG = []
for s in SS:
    x = np.array([s, 1.0, math.sqrt(s * s + 1)])
    assert in_k(x)
    IMG.append(tuple(a(x)))
assert all(IMG[i][0] > IMG[i + 1][0] > 0 for i in range(len(IMG) - 1)) and IMG[-1][0] < 0.1
# on u = 0 only the origin: x_3 = x_1 and x_3^2 >= x_1^2 + x_2^2 give x_2 = 0
assert in_k([1.0, 0.0, 1.0]) and not in_k([1.0, 1e-3, 1.0])

D1, D2, D3 = np.array([-0.45, -0.35]), np.array([1.0, 0.0]), np.array([0.0, 1.0])
H = 1.3


def proj(v):
    return tuple(v[0] * D1 + v[1] * D2 + v[2] * D3)


RIM = [proj((H * math.cos(t), H * math.sin(t), H)) for t in np.linspace(0, 2 * math.pi, 181)]


def hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        out = []
        for q in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (q[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(q)
        return out

    lower, upper = half(pts), half(pts[::-1])
    return lower[:-1] + upper[:-1]


SHAPE = hull(RIM + [(0.0, 0.0)])
ALT = ("Two panels. Left: an upright circular cone with its tip at the origin, in an oblique view, with one line on "
       "its surface drawn in the accent colour; the map sends this line to the origin. Right: the image of the cone "
       "in the plane, the shaded half-plane to the right of the vertical axis. The vertical axis is dashed since it is "
       "not in the image, except the origin, a filled dot. The point (0, 1) is a hollow dot, and four dots in the "
       "image on the horizontal line at height 1 come closer to it.")


@figure("c17-csep-cone-image", size=(FULL, 2.3), panels=2, share=False, aspect="equal", ratios=(1, 1.1), alt=ALT)
def cone_image(left, right):
    left.view(-1.9, 1.7, -0.75, 2.1)
    left.region(SHAPE, color="accent", edge="ink")
    left.curve(RIM, color="ink", width=0.6)
    o = proj((0, 0, 0))
    left.arrow(o, proj((0, 0, 2.0)), color="muted", width=0.4)
    left.label(proj((0, 0, 2.0)), "x_3", pos="left", gap=2)
    left.arrow(o, proj((1.9, 0, 0)), color="muted", width=0.4)
    left.label(proj((1.9, 0, 0)), "x_1", pos="below", gap=2)
    left.arrow(o, proj((0, 1.6, 0)), color="muted", width=0.4)
    left.label(proj((0, 1.6, 0)), "x_2", pos="below", gap=2)
    left.segment(o, proj((H, 0, H)), color="accent", width=1.2)
    left.segment(proj((0.4 * H, 0, 0.4 * H)), (-1.0, 0.25), color="muted", width=0.3)
    left.label((-1.0, 0.25), "(t, 0, t)", pos="left", color="accent", gap=2)
    left.caption = r"the cone $L$"
    right.view(-0.9, 2.1, -1.3, 1.7)
    right.region([(0, -1.3), (2.1, -1.3), (2.1, 1.7), (0, 1.7)], color="accent")
    right.segment((0, -1.3), (0, 1.7), color="ink", width=0.7, dash="dashed")
    right.segment((-0.9, 0), (2.1, 0), color="muted", width=0.4)
    for q in IMG:
        right.point(q, r=1.3, color="accent")
    right.point((0, 1), r=1.7, hollow=True)
    right.label((0, 1), "(0, 1)", pos="left", gap=3)
    right.point((0, 0), r=1.7)
    right.label((0, 0), "0", pos="below left", gap=3)
    right.label((1.3, -0.7), "T(L)", pos="center")
    right.caption = r"the image $T(L)$"

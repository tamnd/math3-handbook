"""G2, Chapter 7, fig:sph-stereographic. Stereographic projection from the north pole N.

(a) A section through N: the line from N through a point x of the sphere meets the plane z = 0 at s(x). Points of
the lower half go inside the unit circle and points of the upper half outside it. (b) The circle C_1 through N is the
section of the sphere by the plane <n, x> = h with n_3 = h; its image is the line a u + b v = h. The circle C_2 does
not pass through N, and its image is a circle. The program checks both images against the formulas of
thm:sph-stereographic-circles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from sphkit import View, circle, sph, unit

N = np.array([0, 0, 1.0])


def s(x):
    return np.array([x[0], x[1]]) / (1 - x[2])


n1 = unit([0.58 * math.cos(math.radians(10)), 0.58 * math.sin(math.radians(10)), 0.81])
h1 = n1[2]
C1 = [p for p in circle(n1, h1, 400) if 1 - p[2] > 0.02]
for p in C1:
    u, v = s(p)
    assert abs(n1[0] * u + n1[1] * v - h1) < 1e-9

n2 = sph(18, -112)
h2 = math.cos(math.radians(20))
C2 = circle(n2, h2, 200)
im2 = np.array([s(p) for p in C2])
c0 = (im2.max(axis=0) + im2.min(axis=0)) / 2
rad = np.linalg.norm(im2 - c0, axis=1)
assert rad.max() - rad.min() < 1e-3 * rad.max()

V = View(28, -60)
E = 2.6


def flat(u, v):
    return np.array([u, v, 0.0])


ALT = ("Two panels. Left: a circle, the section of the sphere through the north pole N, and a horizontal line "
       "through its centre, the plane. Lines from N through two points of the circle, one below the centre and one "
       "above, meet the plane at their images, the first inside the circle and the second outside. Right: a sphere "
       "standing on a square piece of the plane through its equator. A circle on the sphere through N goes to a "
       "straight line in the plane, and a circle that misses N goes to a circle in the plane.")


@figure("g2-sph-stereographic", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def stereographic(a, b):
    a.circle((0, 0), 1, color="ink", width=0.8)
    a.segment((-2.6, 0), (2.6, 0), color="muted", width=0.6)
    a.point((0, 1), "N", pos="above")
    for t, name, pos in ((-50, "x", "below right"), (35, "y", "above right")):
        x = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        sx = x[0] / (1 - x[1])
        a.segment((0, 1), (sx, 0) if sx > x[0] else x, color="accent", width=0.7)
        if sx <= x[0]:
            a.segment(x, (sx, 0), color="accent", width=0.7)
        a.point(x, name, pos=pos)
        a.point((sx, 0), f"s({name})", pos="below left" if name == "x" else "below")  # the line to x goes down right
    a.label((-2.4, 0), "z = 0", pos="above", size="footnotesize")

    sq = [flat(-E, -E), flat(E, -E), flat(E, E), flat(-E, E)]
    b.path([V.P(p) for p in sq], color="muted", width=0.5, closed=True)
    V.outline(b)
    V.curve(b, circle(N), color="muted", width=0.5)
    V.curve(b, C1, color="accent", width=1.1)
    V.curve(b, C2, color="ink", width=1.1)
    d = np.array([-n1[1], n1[0]]) / math.hypot(n1[0], n1[1])
    p0 = h1 * np.array([n1[0], n1[1]]) / (n1[0] ** 2 + n1[1] ** 2)
    line = [p0 + k * d for k in np.linspace(-6, 6, 400)]
    line = [q for q in line if max(abs(q[0]), abs(q[1])) <= E]
    b.path([V.P(flat(*q)) for q in line], color="accent", width=1.1, dash="dashed")
    b.path([V.P(flat(*q)) for q in im2], color="ink", width=1.1, dash="dashed")
    V.point(b, N, "N", pos="above")
    x = max(C2, key=lambda p: p[2])
    b.segment(V.P(N), V.P(flat(*s(x))), color="muted", width=0.5)
    V.point(b, x, None)
    b.point(V.P(flat(*s(x))))
    b.label(V.P(max(C1, key=lambda p: p @ V.right)), "C_1", pos="right")
    b.label(V.P(min(C2, key=lambda p: p @ V.up)), "C_2", pos="below right")

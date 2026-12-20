"""A6, Chapter 13, fig:csa-rotation. The unit quaternion u = (1 + i + j + ij)/2 as a rotation of the pure quaternions.

The map v -> u v ubar sends i to j, j to ij and ij to i, so it is the rotation by 2 pi/3 about the axis
w = (i + j + ij)/sqrt 3. The figure draws the axes i, j, ij in space, the axis w (accent, dashed), the circle through
the three tips (it lies in the plane x1 + x2 + x3 = 1, with centre w/sqrt 3 and radius sqrt(2/3)), and three arcs
i -> j -> ij -> i on it. The program checks with the multiplication of H that u is a unit, that u i ubar = j,
u j ubar = ij and u ij ubar = i, and that u = cos(pi/3) + sin(pi/3) w, so the angle is 2 pi/3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def qmul(x, y):
    a, b = -1, -1
    return (x[0] * y[0] + a * x[1] * y[1] + b * x[2] * y[2] - a * b * x[3] * y[3],
            x[0] * y[1] + x[1] * y[0] + b * (x[3] * y[2] - x[2] * y[3]),
            x[0] * y[2] + x[2] * y[0] + a * (x[1] * y[3] - x[3] * y[1]),
            x[0] * y[3] + x[3] * y[0] + x[1] * y[2] - x[2] * y[1])


U = (0.5, 0.5, 0.5, 0.5)
UBAR = (0.5, -0.5, -0.5, -0.5)
assert qmul(U, UBAR) == (1.0, 0.0, 0.0, 0.0)
E = {"i": (0, 1, 0, 0), "j": (0, 0, 1, 0), "ij": (0, 0, 0, 1)}
for src, dst in (("i", "j"), ("j", "ij"), ("ij", "i")):
    assert qmul(qmul(U, E[src]), UBAR) == tuple(float(t) for t in E[dst])
W = np.array([1.0, 1.0, 1.0]) / math.sqrt(3)
assert abs(math.cos(math.pi / 3) - U[0]) < 1e-12
assert np.allclose(math.sin(math.pi / 3) * W, U[1:])

CENTRE = W / math.sqrt(3)
R = math.sqrt(2 / 3)
TIPS = [np.array(t, float) for t in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
assert all(abs(np.linalg.norm(t - CENTRE) - R) < 1e-12 for t in TIPS)
E1 = (TIPS[0] - CENTRE) / R
E2 = np.cross(W, E1)
assert np.allclose(CENTRE + R * (math.cos(2 * math.pi / 3) * E1 + math.sin(2 * math.pi / 3) * E2), TIPS[1])


def on_circle(t):
    return (CENTRE + R * (math.cos(t) * E1 + math.sin(t) * E2))


ALT = ("Axes i, j and ij in space, with the unit vectors on them drawn as arrows. A dashed line through the origin "
       "is the axis w, along i plus j plus ij. A circle passes through the tips of i, j and ij, and three arrows "
       "along it go from i to j, from j to ij and from ij back to i: a turn by 2 pi over 3 about w.")


@figure("a6-csa-rotation", size=(FULL, 2.6), view=(25, 22), alt=ALT)
def rotation(c):
    c.axes3(1.35, labels=None)
    for name, t in zip(("i", "j", "ij"), TIPS):
        c.arrow3((0, 0, 0), t, color="ink", label=name)
    c.segment3((0, 0, 0), 1.5 * W, color="accent", dash="dashed")
    c.label(tuple(1.5 * W), "w", pos="above", color="accent")
    c.path([tuple(on_circle(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="muted", width=0.5)
    for k in range(3):
        a0 = 2 * math.pi * k / 3 + 0.22
        a1 = 2 * math.pi * (k + 1) / 3 - 0.22
        c.path([tuple(on_circle(t)) for t in np.linspace(a0, a1, 40)], color="accent", width=0.9, arrow="->")
    c.label(on_circle(5 * math.pi / 3) - 0.3 * R * (math.cos(5 * math.pi / 3) * E1 + math.sin(5 * math.pi / 3) * E2),
            r"\tfrac{2\pi}{3}", pos="center", size="footnotesize", color="accent")

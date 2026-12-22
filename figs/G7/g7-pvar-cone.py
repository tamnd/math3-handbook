"""G7, Chapter 2, fig:pvar-cone. The curve y^2 = x^3 - x in the plane z = 1 and its cone y^2 z = x^3 - x z^2.

The program takes points of the curve, checks that all multiples of them satisfy the equation of the cone, and draws
the segments from 0 to these points.
"""

import numpy as np

from mhb.figlib import figure, style

XMAX = 1.55
# The oval over -1 <= x <= 0 and the branch over 1 <= x <= XMAX, each with steps that are fine near y = 0.
u = np.linspace(0, 2 * np.pi, 61)
xo = -0.5 + 0.5 * np.cos(u)
OVAL = np.c_[xo, np.sign(np.sin(u)) * np.sqrt(np.maximum(xo ** 3 - xo, 0)), np.ones_like(u)]
v = np.linspace(-1, 1, 41)
xb = 1 + (XMAX - 1) * v * v
BRANCH = np.c_[xb, np.sign(v) * np.sqrt(np.maximum(xb ** 3 - xb, 0)), np.ones_like(v)]
for C in (OVAL, BRANCH):
    for s in (0.0, 0.3, 0.7, 1.0, -2.0):
        x, y, z = (s * C).T
        assert np.allclose(y * y * z, x ** 3 - x * z * z)

ALT = ("A horizontal plane z = 1 with the curve y^2 = x^3 - x: a closed oval on the left and an open branch on the "
       "right. Segments join the points of both parts to the origin 0 below the plane and form two cone surfaces that "
       "touch only at 0.")


@figure("g7-pvar-cone", size=(3.8, 2.9), view=(-70, 24), alt=ALT)
def cone(cv):
    for C, step in ((OVAL, 5), (BRANCH, 4)):
        for i in range(len(C) - 1):
            cv.polygon3([(0, 0, 0), C[i], C[i + 1]], fill="muted", k=0.7, opacity=0.6, edge=None)
            cv.segment3(C[i], C[i + 1], color="accent", width=1.4)
        for p in C[::step]:
            cv.segment3((0, 0, 0), p, color="muted", width=style.CONSTR)
    cv.path([(-1.6, -1.75, 1), (2.0, -1.75, 1), (2.0, 1.75, 1), (-1.6, 1.75, 1)], color="muted", width=style.CTRL,
            closed=True)
    cv.label((-1.6, 1.75, 1), "z = 1", pos="above", gap=3)
    cv.point((0, 0, 0), "0", pos="below")

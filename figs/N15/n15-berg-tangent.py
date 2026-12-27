"""N15, Chapter 11, fig:berg-tangent. The complex tangent planes of Im w = |z|^2 in the coordinates (x, y, u).

The program checks that the drawn directions satisfy the equation of the complex tangent space.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

RIGHT, BACK, UP = np.array([1.9, 0.0]), np.array([0.42, 0.42]), np.array([0.0, 0.95])
PLACES = (-1.0, -0.5, 0.0, 0.5, 1.0)


def project(x, y, u):
    return tuple(x * RIGHT + y * BACK + u * UP)


for x0 in PLACES:
    # rho = |z|^2 - Im w: a tangent vector (a, b) of C^2 lies in H_p if conj(z) a + (i/2) b = 0
    for a, du in ((1.0, 0.0), (1j, -2 * x0)):
        b = 2j * x0 * a
        assert np.isclose(np.conj(x0) * a + 0.5j * b, 0) and np.isclose(b.real, du)

ALT = ("An axis x with five small flat pieces at five points. The piece in the middle is level. The pieces to the right "
       "go down towards the back, and the outer one is steeper. The pieces to the left go up towards the back, and the "
       "outer one is steeper. Two short axes y and u start at the middle point.")


@figure("n15-berg-tangent", size=(WIDE * 0.65, 2.4), alt=ALT)
def tangent(c):
    c.view(-2.5, 2.75, -1.25, 1.35)
    c.arrow(project(-1.3, 0, 0), project(1.35, 0, 0), color="muted", width=0.8)
    c.label(project(1.35, 0, 0), "x", pos="right", size="footnotesize", gap=3)
    c.arrow((0, 0), project(0, 0, 1.15), color="muted", width=0.8)
    c.label(project(0, 0, 1.15), "u", pos="above", size="footnotesize", gap=2)
    c.arrow((0, 0), project(0, 1.35, 0), color="muted", width=0.8)
    c.label(project(0, 1.35, 0), "y", pos="right", size="footnotesize", gap=3)
    for x0 in PLACES:
        h, k = 0.15, 0.45
        corners = [project(x0 + i * h, j * k, -2 * x0 * j * k) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        c.path(corners, color="accent", width=0.9, closed=True, fill=tint("accent", 0.8), opacity=0.8)
        c.point(project(x0, 0, 0), r=1.7)

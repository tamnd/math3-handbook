"""G8, Chapter 11, fig:rsym-cone.

The cone of the positive definite 2 x 2 matrices with the coordinates x = (a11 - a22)/2, y = a12, z = (a11 + a22)/2: the points
with z > sqrt(x^2 + y^2). The surface det A = z^2 - x^2 - y^2 = 1 up to the distance 1.6 from the matrix 1, eight
geodesics exp(tV) with tr V = 0 in it, four geodesics with tr V different from 0, and the dashed line e^t 1. The front of
the cone, which shows its outer side, is left out, and the curves are drawn over the surface.

The program compares the formula for exp(V) in the coordinates with the eigenvalues, and checks the distance.
"""

import math

import numpy as np

from g8rsymkit import fun
from mhb.figlib import FULL, figure
from rmetkit import Scene, grid

R, TOP = 1.6, 2.45


def ev(a, b, c):
    """exp of the matrix with the coordinates (a, b, c)."""
    q = math.hypot(a, b)
    f = math.sinh(q) / q if q > 1e-12 else 1.0
    return math.exp(c) * np.array([a * f, b * f, math.cosh(q)])


for a, b, c in ((0.3, -0.7, 0.2), (1.0, 0.1, -0.6)):
    E = fun(np.array([[c + a, b], [b, c - a]]), np.exp)
    assert abs(np.array([(E[0, 0] - E[1, 1]) / 2, E[0, 1], (E[0, 0] + E[1, 1]) / 2]) - ev(a, b, c)).max() < 1e-12


def on(r, deg):
    """The point of the surface at the distance r from 1. The norm of V is sqrt(2) |(a, b, c)|."""
    q, t = r / math.sqrt(2), math.radians(deg)
    p = ev(q * math.cos(t), q * math.sin(t), 0.0)
    assert abs(p[2] ** 2 - p[0] ** 2 - p[1] ** 2 - 1) < 1e-12
    return p


ALT = ("A pale cone that opens upward, with a bowl inside it. Eight curves spread from the lowest point of the bowl and stay in it, "
       "four other curves leave it, and a dashed vertical line goes through that point.")


@figure("g8-rsym-cone", size=(0.7 * FULL, 3.0), view=(-65, 27), alt=ALT)
def picture(ax):
    s = Scene(ax)
    eye = s.cam.eye
    front, half = math.atan2(eye[1], eye[0]), math.acos(eye[2] / math.hypot(eye[0], eye[1]))

    def near(i, j):
        """The faces of the cone that show their outer side are left out."""
        return math.cos((j + 0.5) * math.pi / 24 - front) > math.cos(half)

    s.surface(grid(lambda h, u: np.array([h * math.cos(u), h * math.sin(u), h]), 0, TOP, 0, 2 * math.pi, 12, 48),
              color="light", edge="light", width=0.05, k=(0.6, 0.95), skip=near)
    s.surface(grid(on, 0, R, 0, 360, 16, 48), color="muted", edge="muted", width=0.05, k=(0.5, 0.9), opacity=0.6)
    for d in range(0, 360, 45):
        s.curve([on(r, d + 10) for r in np.linspace(0, R, 31)], bias=8.0, color="series1", width=1.0)
    for d, c in ((10, 0.55), (190, 0.55), (10, -0.8), (190, -0.8)):
        u = np.array([math.cos(math.radians(d)), math.sin(math.radians(d))]) * 0.75
        s.curve([ev(t * u[0], t * u[1], t * c) for t in np.linspace(0, 1, 31)], bias=8.0, color="series2", width=1.0)
    s.dot((0, 0, 1), r=0.045, bias=9.0)
    s.draw()
    ax.path([(0, 0, 0), (0, 0, TOP)], color="ink", width=0.7, dash="densely dashed")
    ax.path([(TOP * math.cos(t), TOP * math.sin(t), TOP) for t in np.linspace(0, 2 * math.pi, 97)], color="muted", width=0.7)
    for u in (front + half, front - half):
        ax.path([(0, 0, 0), (TOP * math.cos(u), TOP * math.sin(u), TOP)], color="muted", width=0.7)
    ax.label((0, 0, 1), "1", pos="below right", gap=5, halo=True)
    ax.label((0, 0, TOP), r"e^t \cdot 1", pos="above", gap=3)
    ax.label((0, 0, 0), "0", pos="below", gap=3)

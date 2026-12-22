"""G8, Chapter 3, fig:rgeo-opening.

Two curves of speed 1 on the ellipsoid with the half axes 2, 1.5 and 1, with their acceleration in R^3. (a) A
geodesic of length 4.4. (b) The curve z = 0.5, an ellipse with the half axes 2 cos(30) and 1.5 cos(30) degrees.
The arrows have 0.45 of the length of the acceleration.

The program checks that the acceleration of (a) has no tangential part, that the speed stays 1, and that the
acceleration of (b) is horizontal with a tangential part of at least 0.15 at each arrow.
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid
from g8rgeokit import Quadric, acceleration, frame, geodesic
from mhb.figlib import FULL, figure

S = Quadric()
P0 = ellipsoid(1.75, -0.75)
E1, E2 = frame(S, P0, (0, 1, 0))
P, V = geodesic(S, P0, math.cos(0.52) * E1 + math.sin(0.52) * E2, 4.4, 880)
assert abs(np.linalg.norm(V, axis=1) - 1).max() < 1e-9 and abs((S.w * P * P).sum(axis=1) - 2).max() < 1e-9
H = 4.4 / 880
A = {}
for i in range(60, 881, 95):
    q = (P[i + 1] - 2 * P[i] + P[i - 1]) / H**2 if i < 880 else acceleration(S, P[i], V[i])
    N = S.grad(P[i]) / np.linalg.norm(S.grad(P[i]))
    assert np.linalg.norm(q - (q @ N) * N) < 1e-3
    A[i] = q

a, b = 2 * math.cos(math.pi / 6), 1.5 * math.cos(math.pi / 6)


def ellipse(t):
    return np.array([a * math.cos(t), b * math.sin(t), 0.5])


B = []
for t in np.linspace(-1.0, 2.6, 9):
    s = math.hypot(a * math.sin(t), b * math.cos(t))
    # the acceleration at speed 1 is the curvature a b/s^3 along the inner normal (-b cos t, -a sin t)/s
    q = a * b / s**4 * np.array([-b * math.cos(t), -a * math.sin(t), 0])
    n = S.grad(ellipse(t)) / np.linalg.norm(S.grad(ellipse(t)))
    assert np.linalg.norm(q - (q @ n) * n) > 0.15
    B.append((ellipse(t), q))
ALT = ("Two ellipsoids. On the left a curve runs across the surface, and arrows at nine of its points show into the "
       "ellipsoid at right angles to the surface. On the right a horizontal ellipse near the top, with horizontal "
       "arrows that are not at a right angle to the surface.")


def scene(ax, curve, arrows):
    s = Scene(ax)
    s.surface(grid(ellipsoid, 0, math.pi, 0, 2 * math.pi, 20, 40), color="light", width=0.05, k=(0.45, 0.92),
              opacity=0.6)
    s.curve(curve, bias=0.3, color="ink", width=0.9)
    s.draw()
    for p, q in arrows:
        ax.arrow(p, p + 0.45 * q, color="accent", width=1.0)
        ax.point(p, r=0.9)


@figure("g8-rgeo-opening", size=(FULL, 2.2), panels=2, view=(35, 28), alt=ALT)
def picture(x, y):
    scene(x, P[::8], [(P[i], q) for i, q in A.items()])
    x.caption = r"(a)"
    scene(y, [ellipse(t) for t in np.linspace(0, 2 * math.pi, 121)], B)
    y.caption = r"(b)"

"""G4, Chapter 5, fig:vff-sphere-rotation.

Two panels. (a) The rotation field X(x, y, z) = (-y, x, 0) on S^2, as arrows along five circles of latitude, which
are its integral curves, with the two zeros at the poles. (b) The flow theta_t of X at t = pi/3: a small square
patch of the sphere near the point p and its image under theta_t, which is the rotation by pi/3 about the z-axis.

The program integrates X from p by the classical Runge-Kutta method with 200 steps and checks that the result is
the rotation of p by pi/3 to 1e-10, that the curve keeps its height z and its distance 1 from 0, and that each
arrow is tangent to the sphere.
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation, sphere
from mhb.figlib import FULL, figure


def X(p):
    return np.array([-p[1], p[0], 0.0])


def rk4(p, t, n):
    h = t / n
    for _ in range(n):
        k1 = X(p)
        k2 = X(p + h / 2 * k1)
        k3 = X(p + h / 2 * k2)
        k4 = X(p + h * k3)
        p = p + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return p


P = sphere(math.radians(-95), math.radians(25))
TT = math.pi / 3
Q = rk4(P, TT, 200)
assert np.linalg.norm(Q - rotation([0, 0, 1], TT) @ P) < 1e-10
assert abs(Q[2] - P[2]) < 1e-14 and abs(np.linalg.norm(Q) - 1) < 1e-10
LATS = [math.radians(d) for d in (-60, -30, 0, 30, 60)]
ARR = [sphere(u, v) for v in LATS for u in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
for p in ARR:
    assert abs(p @ X(p)) < 1e-12
PATCH = grid(lambda u, v: sphere(math.radians(-95) + u, math.radians(25) + v), -0.18, 0.18, -0.18, 0.18, 4, 4)
IMG = np.array([[rotation([0, 0, 1], TT) @ q for q in row] for row in PATCH])
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels showing the same sphere. On the left, arrows run around five horizontal circles of the sphere, "
       "with a dot at the top pole. On the right, a small dark square on the sphere and a copy of it "
       "turned around the vertical axis, joined by an arc of a horizontal circle.")


@figure("g4-vff-sphere-rotation", size=(FULL, 2.5), panels=2, view=(-60, 22), share=False, alt=ALT)
def sphere_rotation(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.88))
    for v in LATS:
        s.curve([sphere(u, v) * 1.005 for u in np.linspace(0, 2 * math.pi, 121)], color="muted", width=0.5)
    for p in ARR:
        s.arrow(p * 1.01, p * 1.01 + 0.3 * X(p), color="series1", width=0.7)
    s.draw()
    s = Scene(a)
    s.dot(np.array([0, 0, 1.01]), r=0.045)
    s.draw()
    a.label((0, 0, 1.02), "N", pos="above", size="footnotesize", gap=7)
    s = Scene(b)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.88))
    s.draw()
    s = Scene(b)
    s.surface(PATCH * 1.01, color="series2", edge="series2", width=0.3, k=(0.3, 0.5))
    s.surface(IMG * 1.01, color="series2", edge="series2", width=0.3, k=(0.3, 0.5))
    s.curve([rotation([0, 0, 1], t) @ P * 1.01 for t in np.linspace(0, TT, 40)], color="series1", width=1.0)
    s.dot(P * 1.012, r=0.035)
    s.dot(Q * 1.012, r=0.035)
    s.draw()
    b.label(P * 1.02, "p", pos="left", size="footnotesize", gap=14, halo=True)
    b.label(Q * 1.02, r"\theta_t(p)", pos="right", size="footnotesize", gap=16, halo=True)

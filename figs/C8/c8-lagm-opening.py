"""C8, Chapter 2, fig:lagm-opening. A motion of the double pendulum on its configuration space, the torus.

The double pendulum starts at rest at theta1 = 2.5, theta2 = 2 and moves for 0 <= t <= 12 (Runge-Kutta, step 0.005).
The point (theta1, theta2) is drawn on a torus of revolution with the radii 2 and 0.75, with theta1 around the axis
and theta2 around the tube. The program asserts that the energy keeps the value 2.018434 to 1e-6 and that a run with
half the step ends at the same point to 1e-5.
"""

import math

import numpy as np
from lagmkit import START, Scene, double, double_energy, grid, rk4, torus

from mhb.figlib import figure, style

H, N = 0.005, 2400
RUN = rk4(double, START, H, N)
FINE = rk4(double, START, H / 2, 2 * N)
assert abs(double_energy(RUN[0]) - 2.018434) < 5e-7
assert np.max(np.abs(double_energy(RUN) - double_energy(RUN[0]))) < 1e-6
assert np.max(np.abs(RUN[-1] - FINE[-1])) < 1e-5
A, B = 2.0, 0.75

def visible(p, eye):
    """True when the ray from the point p of the torus toward the eye does not meet the solid torus again."""
    for t in np.linspace(0.03, 6.0, 400):
        x, y, z = p + t * eye
        if (math.hypot(x, y) - A) ** 2 + z * z < B * B - 1e-3:
            return False
    return True


ALT = ("A shaded torus seen from above and from the side. A smooth curve starts at a dot, with a sharp turn, and winds "
       "over the surface with several loops. Its parts behind the torus are dashed. Two arrows show the directions of the angles: theta one runs along the "
       "ring around the axis, and theta two runs around the tube.")


@figure("c8-lagm-opening", size=(4.4, 2.9), view=(-60, 42), alt=ALT)
def opening(c):
    s = Scene(c)
    s.surface(grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 72, 36), color="ink", edge="muted", width=0.08, k=(0.8, 0.98))
    s.draw()
    pts = [torus(q[0], q[1], A, B) for q in RUN[::8]]
    seen = [visible(p, c.camera.eye) for p in pts]
    i = 0
    while i < len(pts) - 1:
        j = i
        while j < len(pts) - 1 and seen[j] == seen[i]:
            j += 1
        piece = [tuple(p) for p in pts[i:j + 1]]
        if seen[i]:
            c.path(piece, color="accent", width=style.CURVE)
        else:
            c.path(piece, color="accent", width=style.CTRL, dash="dashed")
        i = j
    c.point(tuple(pts[0]), color="ink", r=2.4)
    out = [(3.05 * math.cos(u), 3.05 * math.sin(u), 0) for u in np.linspace(-1.35, -0.75, 25)]
    c.path(out, color="ink", width=style.VECTOR, arrow="->")
    c.label(tuple(1.03 * np.array(out[12])), r"\theta_1", pos="below right", gap=3)
    ring = [torus(-2.2, v, A, B + 0.22) for v in np.linspace(-0.5, 1.2, 25)]
    c.path(ring, color="ink", width=style.VECTOR, arrow="->")
    c.label(ring[6], r"\theta_2", pos="left", gap=4)

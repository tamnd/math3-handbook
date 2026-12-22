"""C8, Chapter 2, fig:lagm-dalembert. D'Alembert's principle for a point on the unit sphere.

The point x has the longitude -0.6 and the latitude 0.35 on the unit sphere, the velocity v = 0.95 (e1 + 0.5 e2) in
its tangent plane and the force F = (0, 0, -0.8), with m = 1. By eq:lagm-constraint-force the acceleration of the
ideal constraint is x'' = F - (F . x + |v|^2) x. The program asserts that x'' has the normal part -|v|^2, that
x'' - F is orthogonal to both vectors of a basis of the tangent plane, and that it is not zero.
"""

import math

import numpy as np
from lagmkit import Scene, grid, patch, sphere, tangent_frame

from mhb.figlib import figure, style

X = sphere(-0.6, 0.35)
E1, E2 = tangent_frame(X)
V = 0.95 * (E1 + 0.5 * E2)
F = np.array([0.0, 0.0, -0.8])
ACC = F - (F @ X + V @ V) * X
R = ACC - F
assert abs(ACC @ X + V @ V) < 1e-12
assert abs(R @ E1) < 1e-12 and abs(R @ E2) < 1e-12 and np.linalg.norm(R) > 0.2
W = 0.8 * (0.8 * E1 + 0.6 * E2)

ALT = ("A shaded sphere with a square piece of the tangent plane at a point x. From x one arrow w runs inside the "
       "plane, one arrow F points straight down, and one arrow m x'' points down into the sphere. The arrow from the "
       "tip of F to the tip of m x'' is parallel to the normal line of the plane at x.")


@figure("c8-lagm-dalembert", size=(4.2, 3.2), view=(28, 14), alt=ALT)
def dalembert(c):
    s = Scene(c)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 60, 30), color="ink", edge="muted", width=0.08,
              k=(0.8, 0.98))
    s.draw()
    c.path([tuple(p) for p in (X + 0.7 * (a * E1 + b * E2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)))],
           color="muted", width=style.CTRL, closed=True, fill="white", opacity=0.6)
    c.segment(tuple(X), tuple(X + 0.75 * X), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(tuple(X), tuple(X + W), color="ink", width=style.VECTOR, label=r"\mathbf{w}", pos="above")
    c.arrow(tuple(X), tuple(X + F), color="ink", width=style.VECTOR, label=r"\mathbf{F}", at=0.5, pos="left")
    c.arrow(tuple(X), tuple(X + ACC), color="ink", width=style.VECTOR, label=r"m\mathbf{x}''", at=0.55, pos="above right")
    c.arrow(tuple(X + F), tuple(X + ACC), color="accent", width=style.CURVE)
    c.label(tuple(X + F + 0.45 * R), r"m\mathbf{x}'' - \mathbf{F}", pos="below left", color="accent", gap=4)
    c.point(tuple(X), r"\mathbf{x}", pos="above", gap=5, color="ink", r=1.8)

"""G8, Chapter 2, fig:lcc-hessian.

Left: the torus ((2 + cos v) cos u, sin v, (2 + cos v) sin u) that stands upright, with the height function f = (2 + cos v)
sin u and its four critical points, at the heights 3, 1, -1 and -3. Right: at each critical point the graph of half the
Hessian of f over the tangent plane, z = (a x^2 + b y^2)/2 on the square |x|, |y| <= 1, where a is the eigenvalue
along the parallel circle and b the one along the small circle.

At a critical point the Hessian is the matrix of second derivatives of f in orthonormal coordinates. The program computes
it by differences in the coordinates (2 + cos v) u and v, and checks (-1/3, -1), (-1, 1), (1, -1) and (1/3, 1).
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from mhb.figlib import FULL, figure


def torus(u, v):
    r = 2 + math.cos(v)
    return np.array([r * math.cos(u), math.sin(v), r * math.sin(u)])


def f(u, v):
    return torus(u, v)[2]


H = 1e-4
UP, DOWN = math.pi / 2, -math.pi / 2
CRIT = [(UP, 0.0, 3, -1 / 3, -1), (UP, math.pi, 1, -1, 1), (DOWN, math.pi, -1, 1, -1), (DOWN, 0.0, -3, 1 / 3, 1)]
for u, v, height, a, b in CRIT:
    r = 2 + math.cos(v)
    assert abs(f(u, v) - height) < 1e-12
    assert abs((f(u + H, v) - 2 * f(u, v) + f(u - H, v)) / (H * r) ** 2 - a) < 1e-5
    assert abs((f(u, v + H) - 2 * f(u, v) + f(u, v - H)) / H ** 2 - b) < 1e-5
    assert abs(f(u + H, v + H) - f(u + H, v - H) - f(u - H, v + H) + f(u - H, v - H)) < 1e-12
ALT = ("Two panels. On the left, a torus that stands upright like a wheel, with four marked points on its vertical "
       "axis at the heights 3, 1, -1 and -3. On the right, four small surfaces: a cap at the height 3, a saddle at 1, a "
       "saddle at -1 and a bowl at -3.")


@figure("g8-lcc-hessian", size=(FULL, 2.7), panels=2, ratios=(1.0, 1.0), share=False, view=(-62, 16), alt=ALT)
def hessian(a, b):
    s = Scene(a)
    s.surface(grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 48, 20), color="light", width=0.05, k=(0.3, 0.9), opacity=0.75)
    s.draw()
    for u, v, height, _, _ in CRIT:
        a.point(torus(u, v), str(height), pos="above" if height in (3, -1) else "below", size="footnotesize",
                color="accent", lcolor="ink", r=2.0, halo=True, gap=4)
    s = Scene(b)
    places = [(-1.7, 1.25), (1.7, 1.25), (-1.7, -1.25), (1.7, -1.25)]
    for (u, v, height, p, q), (x, y) in zip(CRIT, places):
        c = x * s.cam.right + y * s.cam.up

        def graph(i, j, c=c, p=p, q=q):
            return c + np.array([i, j, (p * i * i + q * j * j) / 2])

        s.surface(grid(graph, -1, 1, -1, 1, 10, 10), color="accent", width=0.1, k=(0.35, 0.85))
        s.draw()
        b.point(c, color="ink", r=1.7)
        b.label(c - 1.15 * s.cam.up, str(height), pos="center", size="footnotesize")

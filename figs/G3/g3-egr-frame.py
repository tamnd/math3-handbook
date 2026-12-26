"""G3, Chapter 7, fig:egr-frame.

Left: the torus x(u, v) = ((A + R cos v) cos u, (A + R cos v) sin u, R sin v) with A = 2 and R = 0.8, and the frame
x_u, x_v, N at five points of the coordinate curve v = 0.6, for 0 <= u <= 4 pi/3 (half lengths for x_u). Right:
the components of x_uu in this frame, Gamma^1_11 = 0, Gamma^2_11 = (A + R cos v) sin v / R and
e = -cos v (A + R cos v), as functions of v. They do not depend on u.

The method: the program computes x_uu, x_u, x_v and N by central differences, solves x_uu = a x_u + b x_v + c N
for a, b, c, and checks a = 0, b = Gamma^2_11 and c = e at points of the curve (eq:egr-frame, ex:egr-revolution).
"""

import math

import numpy as np

from g3kit import Scene, grid, partials, unit_normal
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
V0 = 0.6


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


def gamma211(v):
    return (A + R * math.cos(v)) * math.sin(v) / R


def e_coef(v):
    return -math.cos(v) * (A + R * math.cos(v))


def components(u, v, h=1e-4):
    xu, xv = partials(torus, u, v)
    n = unit_normal(torus, u, v)
    xuu = (torus(u + h, v) - 2 * torus(u, v) + torus(u - h, v)) / h ** 2
    return np.linalg.solve(np.column_stack([xu, xv, n]), xuu)


for u in (0.0, 1.0, 2.5):
    for v in (V0, -1.2, 2.0):
        a, b, c = components(u, v)
        assert abs(a) < 1e-5 and abs(b - gamma211(v)) < 1e-5 and abs(c - e_coef(v)) < 1e-5
ALT = ("Two panels. Left: part of a torus with a curve running around it near the top; at five points of the curve "
       "three arrows show the frame: one along the curve, one across it toward the top, one standing out of the "
       "surface. Right: a graph over v of three curves: a flat line at zero, a wave that is positive for v between 0 "
       "and pi, and a curve that is lowest at v = 0.")
US = np.linspace(0, 4 * math.pi / 3, 5)


@figure("g3-egr-frame", size=(FULL, 2.3), panels=2, ratios=(1.25, 1.0), share=False, view=(-70, 38), alt=ALT)
def frame(a, b):
    s = Scene(a)
    s.surface(grid(torus, -0.3, 4 * math.pi / 3 + 0.5, -math.pi, math.pi, 30, 16), color="light", edge="muted",
              width=0.03, k=(0.2, 0.75))
    s.curve([torus(u, V0) for u in np.linspace(-0.3, 4 * math.pi / 3 + 0.5, 60)], color="ink", width=1.0,
            bias=0.22)
    for u in US:
        p = torus(u, V0)
        xu, xv = partials(torus, u, V0)
        n = unit_normal(torus, u, V0)
        s.arrow(p, p + 0.5 * xu, color="series1", width=0.9, bias=0.3)
        s.arrow(p, p + xv, color="series2", width=0.9, bias=0.3)
        s.arrow(p, p + 0.9 * n, color="series3", width=0.9, bias=0.3)
        s.dot(p, r=0.05, bias=0.35)
    s.draw()
    b.camera = None
    b.axes(-math.pi, math.pi, -3.2, 3.2, xlabel="v", ylabel="", xticks=[-math.pi, -math.pi / 2, V0, math.pi / 2],
           xticklabels=[r"-\pi", r"-\pi/2", "0.6", r"\pi/2"], yticks=[-2, 2], zero="", halo=True)
    b.function(lambda v: 0.0, -math.pi, math.pi, color="series1", width=1.0)
    b.function(gamma211, -math.pi, math.pi, color="series2", width=1.0)
    b.function(e_coef, -math.pi, math.pi, color="series3", width=1.0)
    for f in (lambda v: 0.0, gamma211, e_coef):
        b.point((V0, f(V0)))
    b.label((-2.4, 0.0), r"\Gamma^1_{11}", pos="above", size="footnotesize", color="series1", halo=True)
    b.label((1.9, gamma211(1.9)), r"\Gamma^2_{11}", pos="above right", size="footnotesize", color="series2")
    b.label((1.1, e_coef(1.1)), "e", pos="right", size="footnotesize", color="series3", halo=True)

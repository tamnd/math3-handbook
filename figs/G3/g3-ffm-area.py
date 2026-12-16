"""G3, Chapter 4, fig:ffm-area.

Left: the rectangle Q = [-1.5, -0.2] x [-0.6, 1.0] of parameters with one small cell of size du x dv = 0.26 x 0.32.
Right: the torus x(u, v) = ((A + R cos v) cos u, (A + R cos v) sin u, R sin v) with A = 2 and R = 0.8, the region
R = x(Q), and at the corner x(u0, v0) of the cell the parallelogram on du x_u and dv x_v.

The method: the torus is drawn as shaded faces in the order of depth. The program checks that the area of R by
def:ffm-area, R (A (u1 - u0)(v1 - v0) + R (u1 - u0)(sin v1 - sin v0)), agrees with a fine midpoint sum, and that the
parallelogram has an area within 15 percent of the area of the curved cell.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
U0, U1, V0, V1 = -1.5, -0.2, -0.6, 1.0
DU, DV = 0.26, 0.32
CU, CV = -0.98, 0.36                       # the corner of the cell


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


def cell_area(u0, u1, v0, v1, n=200):
    vs = v0 + (np.arange(n) + 0.5) * (v1 - v0) / n
    return float((R * (A + R * np.cos(vs))).sum() * (v1 - v0) / n * (u1 - u0))


exact = R * (A * (U1 - U0) * (V1 - V0) + R * (U1 - U0) * (math.sin(V1) - math.sin(V0)))
assert abs(cell_area(U0, U1, V0, V1) - exact) < 1e-4
XU, XV = partials(torus, CU, CV)
para = np.linalg.norm(np.cross(DU * XU, DV * XV))
assert abs(para / cell_area(CU, CU + DU, CV, CV + DV) - 1) < 0.15
ALT = ("Two panels. Left: a rectangle Q in the (u, v) plane with a grid and one small shaded cell. Right: a torus with "
       "a shaded curved region, the image of the rectangle, and on it a small curved cell with two arrows from one "
       "corner along the coordinate directions spanning a parallelogram.")


@figure("g3-ffm-area", size=(FULL, 2.3), panels=2, ratios=(0.7, 1.3), share=False, view=(-50, 35), alt=ALT)
def area(a, b):
    a.axes(-1.8, 0.3, -0.9, 1.3, xlabel="u", ylabel="v", xticks=(), yticks=(), zero="")
    for k in range(6):
        u = U0 + k * (U1 - U0) / 5
        a.path([(u, V0), (u, V1)], color="muted", width=0.3)
    for k in range(6):
        v = V0 + k * (V1 - V0) / 5
        a.path([(U0, v), (U1, v)], color="muted", width=0.3)
    a.polygon([(U0, V0), (U1, V0), (U1, V1), (U0, V1)], fill="accent", color="ink", width=0.6, opacity=0.3)
    a.polygon([(CU, CV), (CU + DU, CV), (CU + DU, CV + DV), (CU, CV + DV)], fill="accent", color="ink", width=0.6)
    a.label((U0, V1), "Q", pos="above left")
    s = Scene(b)
    rest = dict(color="muted", edge="light", width=0.05, k=(0.55, 0.95))
    s.surface(grid(torus, U1, U0 + 2 * math.pi, -math.pi, math.pi, 44, 24), **rest)
    s.surface(grid(torus, U0, U1, V1, V0 + 2 * math.pi, 10, 20), **rest)
    s.surface(grid(torus, U0, U1, V0, V1, 10, 10), color="accent", edge="accent", width=0.05, k=(0.35, 0.8),
              skip=lambda i, j: i in (4, 5) and j in (6, 7))          # the faces of the cell
    s.surface(grid(torus, CU, CU + DU, CV, CV + DV, 2, 2), color="accent", edge="ink", width=0.2, k=(0.1, 0.4))
    for t in np.linspace(V0, V1, 6):
        s.curve([torus(u, t) for u in np.linspace(U0, U1, 30)], color="muted", width=0.3, bias=0.05)
    for t in np.linspace(U0, U1, 6):
        s.curve([torus(t, v) for v in np.linspace(V0, V1, 30)], color="muted", width=0.3, bias=0.05)
    p = torus(CU, CV)
    s.arrow(p, p + DU * XU, bias=5, color="ink", width=0.8)
    s.arrow(p, p + DV * XV, bias=5, color="ink", width=0.8)
    s.draw()
    b.label(p + DU * XU, r"\Delta u\,\mathbf{x}_u", pos="below right", size="footnotesize")
    b.label(p + DV * XV, r"\Delta v\,\mathbf{x}_v", pos="above left", size="footnotesize")
    b.label(torus(U1, V1), "R", pos="above")

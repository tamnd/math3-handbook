"""G4, Chapter 8, fig:dfm-opening.

Three panels. (a) A 1-form as a stack of level lines: the lines f = k/2 of f(x, y) = x + y^2/4 on the plane, with a
vector v = (0.9, 0.6) at p = (0.2, 0.5). The value (df)_p(v) = v_x + (y/2) v_y = 1.05 counts the lines that v
crosses, in units of the spacing 1/2: about 2.1 of them. (b) A 2-form as a field of small oriented squares on S^2:
tangent squares of one area at the five points of
the front half, each with an arc that turns from the east to the north, the
orientation of the outward normal. (c) The form d theta ∧ d phi on T^2, drawn on the square [0, 2 pi]^2 with its
opposite sides glued: sixteen equal cells, each with the same counterclockwise arc.

The program checks the value (df)_p(v) = 1.05 by a difference quotient of f, that the squares of (b) are tangent
to the sphere with the area (2r)^2 and that e1 x e2 is the outward normal, and that the cells of (c) have the area
(pi/2)^2.
"""

import math

import numpy as np

from g4kit import Scene, grid, patch, sphere, tangent_frame
from mhb.figlib import FULL, figure


def f(x, y):
    return x + y * y / 4


P, V = np.array([0.2, 0.5]), np.array([0.9, 0.6])
H = 1e-6
DF = np.array([(f(P[0] + H, P[1]) - f(P[0] - H, P[1])) / (2 * H), (f(P[0], P[1] + H) - f(P[0], P[1] - H)) / (2 * H)])
VAL = DF @ V
assert abs(VAL - 1.05) < 1e-9
assert abs(VAL / 0.5 - 2.1) < 1e-9
# The count of lines f = k/2 that the segment from p to p + v crosses.
f0, f1 = f(*P), f(*(P + V))
CROSS = sum(1 for k in range(-10, 10) if min(f0, f1) < k / 2 < max(f0, f1))
assert CROSS == 2

R = 0.13
PTS = [sphere(u, v) for u, v in [(-0.9, 0.5), (-0.2, 0.2), (0.5, 0.55), (-0.55, -0.35), (0.25, -0.4),
                                  (-1.2, -0.05), (0.9, 0.05), (-0.3, 0.95)]]
SQUARES = []
for c in PTS:
    e1, e2 = tangent_frame(c)
    assert abs(e1 @ c) < 1e-12 and abs(e2 @ c) < 1e-12
    assert np.allclose(np.cross(e1, e2), c)
    SQ = patch(c * 1.01, e1, e2, R, n=1)
    assert abs(np.linalg.norm(np.cross(SQ[1, 0] - SQ[0, 0], SQ[0, 1] - SQ[0, 0])) - (2 * R) ** 2) < 1e-12
    SQUARES.append((c, e1, e2, SQ))
CELL = math.pi / 2
assert abs(CELL ** 2 - (2 * math.pi) ** 2 / 16) < 1e-12
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Three panels. On the left, parallel curved level lines bend across the plane, and an arrow from a point "
       "crosses two of them. In the middle, a sphere carries five small tangent squares, each with a curved "
       "arrow that turns the same way. On the right, a square divided into sixteen equal cells, each with the "
       "same counterclockwise curved arrow.")


def arc_pts(c, e1, e2, r, a0=-0.4, a1=1.9 * math.pi / 2, n=24):
    return [c + r * (math.cos(t) * e1 + math.sin(t) * e2) for t in np.linspace(a0, a1, n)]


@figure("g4-dfm-opening", size=(FULL, 2.2), panels=3, ratios=(1, 1, 1), view=(-60, 22), share=False, alt=ALT)
def opening(a, b, c):
    a.view(-1.2, 1.9, -1.4, 1.4)
    ys = np.linspace(-1.4, 1.4, 81)
    for k in range(-2, 5):
        a.path([(k / 2 - y * y / 4, y) for y in ys], color="series1", width=0.7)
    a.arrow(P, P + V, color="series2", width=1.0)
    a.point(P, r=1.4)
    a.label(P, "p", pos="below left", gap=2.5, size="footnotesize", halo=True)
    a.label(P + 0.55 * V, "v", pos="above left", gap=3.0, color="series2", size="footnotesize", halo=True)
    s = Scene(b)
    s.surface(S, color="muted", edge="muted", width=0.05, k=(0.75, 0.92), opacity=0.6)
    s.draw()
    for p, e1, e2, SQ in SQUARES:
        if (p @ s.cam.eye) < 0.35:
            continue
        s.surface(SQ, color="series1", edge="series1", width=0.4, k=(0.55, 0.75))
        pts = arc_pts(p * 1.02, e1, e2, 0.6 * R)
        s.items.append((s.depth(p) + 0.08, "path", (pts, dict(color="ink", width=0.5, arrow="->"))))
    s.draw()
    c.view(-0.5, 2 * math.pi + 0.5, -0.5, 2 * math.pi + 0.5)
    L = 2 * math.pi
    for k in range(5):
        c.path([(k * CELL, 0), (k * CELL, L)], color="muted", width=0.5)
        c.path([(0, k * CELL), (L, k * CELL)], color="muted", width=0.5)
    for i in range(4):
        for j in range(4):
            cx, cy = (i + 0.5) * CELL, (j + 0.5) * CELL
            pts = [(cx + 0.42 * math.cos(t), cy + 0.42 * math.sin(t)) for t in np.linspace(-0.4, 0.95 * math.pi, 24)]
            c.path(pts, color="series1", width=0.6, arrow="->")
    c.label((L, 0), r"\theta", pos="below", gap=3.0, size="footnotesize")
    c.label((0, L), r"\varphi", pos="left", gap=3.0, size="footnotesize")

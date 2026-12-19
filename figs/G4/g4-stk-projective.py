"""G4, Chapter 9, fig:stk-projective.

Two panels. (a) The unit sphere seen from the side, with a small triangle p1 p2 p3 near the north pole and its image
-p1, -p2, -p3 under the antipodal map near the south pole. Arrows run p1 -> p2 -> p3 and -p1 -> -p2 -> -p3.
(b) Both triangles in the plane of the eye: the first seen from above the north pole, with the screen coordinates
(x, y), and the second seen from below the south pole, with the screen coordinates (x, -y), so that each is seen
from outside the sphere.

The program checks that det(p, p2 - p1, p3 - p1) > 0 at the centre p of the first triangle (counterclockwise seen
from outside), that the same determinant is negative for the image triangle at its centre -p, and that the signed
areas of the two drawn triangles in (b) have opposite signs.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure

LAT = 0.85
P = [sphere(u, LAT) for u in (0.0, 2 * math.pi / 3, 4 * math.pi / 3)]
Q = [-p for p in P]
CP, CQ = sum(P) / 3, sum(Q) / 3
assert np.linalg.det(np.array([CP, P[1] - P[0], P[2] - P[0]])) > 0
assert np.linalg.det(np.array([CQ, Q[1] - Q[0], Q[2] - Q[0]])) < 0
TOP = [np.array([p[0], p[1]]) for p in P]
BOT = [np.array([q[0], -q[1]]) for q in Q]


def signed_area(t):
    (x1, y1), (x2, y2), (x3, y3) = t
    return 0.5 * ((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))


assert signed_area(TOP) > 0 > signed_area(BOT)
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 24, 12)
ALT = ("Two panels. On the left, a sphere seen from the side, with a small triangle with arrows near the top and "
       "its mirror image through the centre near the bottom. On the right, the two triangles drawn flat: the top "
       "one turns counterclockwise and the bottom one, seen from below, turns clockwise.")


def edges(pts):
    return [(pts[k], pts[(k + 1) % 3]) for k in range(3)]


@figure("g4-stk-projective", size=(FULL, 2.3), panels=2, ratios=(1, 1.4), view=(-60, 28), share=False, alt=ALT)
def projective(a, b):
    s = Scene(a)
    s.surface(SPH, color="muted", edge="muted", width=0.05, k=(0.75, 0.92), opacity=0.55)
    for pts, col in ((P, "series1"), (Q, "series2")):
        for p, q in edges(pts):
            m = 1.03 * (p + 0.62 * (q - p))
            s.curve([1.03 * p, m], color=col, width=0.9, bias=0.4)
            s.arrow(m, 1.03 * (p + 0.66 * (q - p)), bias=0.4, color=col, width=0.9)
            s.curve([1.03 * (p + 0.66 * (q - p)), 1.03 * q], color=col, width=0.9, bias=0.4)
    s.draw()
    a.label(1.05 * P[0], "p_1", pos="right", gap=2.0, size="footnotesize", color="series1")
    a.label(1.05 * Q[0], "-p_1", pos="left", gap=2.0, size="footnotesize", color="series2")
    b.view(-1.2, 1.8, -0.8, 0.8)
    for pts, off, col, name in ((TOP, -0.6, "series1", "p"), (BOT, 1.15, "series2", "-p")):
        sh = [np.array([off, 0.0]) + 0.9 * t for t in pts]
        b.polygon([tuple(t) for t in sh], color=col, width=0.6)
        for p, q in edges(sh):
            b.arrow(tuple(p + 0.35 * (q - p)), tuple(p + 0.62 * (q - p)), color=col, width=0.9)
        for k, t in enumerate(sh):
            b.label(tuple(t), f"{name}_{k + 1}", pos="auto", gap=2.0, size="footnotesize", color=col)
    b.label((-0.6, -0.72), r"\text{from above}", size="footnotesize")
    b.label((1.15, -0.72), r"\text{from below}", size="footnotesize")

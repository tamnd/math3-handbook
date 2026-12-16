"""G1, Chapter 3, fig:spq-opening. A square with its edges glued in pairs gives a torus.

(a) The square [0, 1]^2 with the edge word a b a^-1 b^-1: the bottom and top edges carry one arrow (a), the left and
right edges two arrows (b), and edges with the same letter are glued so that the arrows match. (b) The torus as the
image of the map q(s, t) = F(2 pi s, 2 pi t + pi / 2) with F(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u,
r sin v), which is constant exactly on the classes of the gluing. The edge a (t = 0) goes to the top circle v = pi / 2,
round the hole, and the edge b (s = 0) to the circle u = 0 round the tube. The program checks on a grid that q identifies opposite edges and nothing else.
"""

import math

import numpy as np
from spqkit import surface, torus, torus_inside

from mhb.figlib import FULL, figure

R, r = 1.0, 0.42
F = torus(R, r)


def q(s, t):
    return F(2 * math.pi * s, 2 * math.pi * t + math.pi / 2)


N = 24
grid = [(i / N, j / N) for i in range(N + 1) for j in range(N + 1)]
for s, t in grid:
    for s2, t2 in grid:
        same = np.allclose(q(s, t), q(s2, t2), atol=1e-9)
        glued = (s % 1, t % 1) == (s2 % 1, t2 % 1)
        assert same == glued
ALT = ("Two panels. (a) A square. The bottom and top edges are labelled a and carry one arrow pointing right; the left "
       "and right edges are labelled b and carry two arrows pointing up. (b) A shaded torus. A thick circle labelled a "
       "runs round the top of the torus, round the hole, and a thick circle labelled b runs round the tube.")


def edge(c, p, q, n, label, pos, color):
    c.segment(p, q, color=color, width=1.4)
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    for k in range(n):
        m = (p + q) / 2 + d * 0.13 * (k - (n - 1) / 2)
        c.arrow(m - 0.06 * d, m + 0.06 * d, color=color, width=1.4)
    c.label((p + q) / 2, label, pos=pos, color=color, size="footnotesize", gap=5)


@figure("g1-spq-opening", size=(FULL, 2.2), panels=2, view=(-60, 28), alt=ALT)
def opening(a, b):
    a.view(-0.35, 1.35, -0.2, 1.2)
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.85)
    edge(a, (0, 0), (1, 0), 1, "a", "below", "accent")
    edge(a, (0, 1), (1, 1), 1, "a", "above", "accent")
    edge(a, (0, 0), (0, 1), 2, "b", "left", "ink")
    edge(a, (1, 0), (1, 1), 2, "b", "right", "ink")
    us = np.linspace(0, 2 * math.pi, 241)
    ring = [F(u, math.pi / 2) * np.array([1, 1, 1.02]) for u in us]
    u0 = 0.0
    tube = [F(u0, v) * 1.0 + (F(u0, v) - torus_inside(R)(F(u0, v))) * 0.03 for v in us]
    surface(b, F, 0, 2 * math.pi, 0, 2 * math.pi, 48, 24, inside=torus_inside(R),
            curves=[(ring, {"color": "accent", "width": 1.4}), (tube, {"color": "ink", "width": 1.4})])
    b.label(F(math.radians(-60), math.pi / 2), "a", pos="above", color="accent", size="footnotesize", gap=4)
    b.label(F(u0, 0), "b", pos="right", size="footnotesize", gap=4)

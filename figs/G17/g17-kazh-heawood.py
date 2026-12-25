"""G17, Chapter 8, fig:kazh-heawood.

The link graph of the seven relations x_i x_(i+1) x_(i+3) = 1. The program builds the edges from the relations, checks
that each vertex has three edges and that two points have exactly one line in common, computes the eigenvalue
lambda_1 = 1 - sqrt(2)/3, and draws the graph round a loop through all vertices.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

EDGES = []
for i in range(7):
    x, y, z = i, (i + 1) % 7, (i + 3) % 7
    EDGES += [(x, y), (y, z), (z, x)]                  # (a, b) joins x_a^-1 and x_b
assert len(set(EDGES)) == 21
LINES = {a: {b for c, b in EDGES if c == a} for a in range(7)}
assert all(LINES[a] == {(a + 1) % 7, (a + 2) % 7, (a + 4) % 7} for a in range(7))
assert all(len(LINES[a] & LINES[b]) == 1 for a in range(7) for b in range(a))
W = np.zeros((14, 14))
for a, b in EDGES:
    W[7 + a, b] = W[b, 7 + a] = 1
VALUES = np.sort(1 - np.linalg.eigvalsh(W) / 3)
assert abs(VALUES[0]) < 1e-12 and abs(VALUES[1] - (1 - math.sqrt(2) / 3)) < 1e-12
LOOP = []
for k in range(7):
    LOOP += [("line", -k % 7), ("point", (1 - k) % 7)]
POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * (i + 0.5) / 14), math.sin(math.pi / 2 - 2 * math.pi * (i + 0.5) / 14))
       for i, v in enumerate(LOOP)}
assert len(POS) == 14
HEAVY = EDGES[:3]
assert HEAVY == [(0, 1), (1, 3), (3, 0)]
ALT = ("Fourteen vertices on a circle, by turns a filled dot for a point and a circle for a line, with labels x_0 to "
       "x_6 and their inverses. Neighbours on the circle are joined, and each vertex has one more edge that crosses "
       "the inside. Three thick edges join the inverse of x_0 to x_1, the inverse of x_1 to x_3 and the inverse of "
       "x_3 to x_0.")


@figure("g17-kazh-heawood", size=(WIDE, 3.2), alt=ALT)
def heawood(c):
    c.view(-1.35, 1.35, -1.2, 1.2)
    for a, b in EDGES:
        heavy = (a, b) in HEAVY
        c.path([POS["line", a], POS["point", b]], color="accent" if heavy else "ink", width=2.0 if heavy else 0.6)
    for (kind, j), p in POS.items():
        c.point(p, hollow=kind == "line", r=2.8)
        out = math.degrees(math.atan2(p[1], p[0]))
        c.label(p, f"x_{j}" if kind == "point" else f"x_{j}^{{-1}}", pos=out, gap=5)

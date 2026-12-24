"""G9, Chapter 10, fig:exot-e8. The graph E_8 and eight spheres.

The program checks that the matrix with 2 on the diagonal and 1 for each edge has the determinant 1 and is positive definite, and that two
spheres of the picture touch exactly if their vertices are joined.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

PLACES = [(0, 0), (0, 1), (-1, 0), (-2, 0), (1, 0), (2, 0), (3, 0), (4, 0)]
EDGES = [(0, 1), (0, 2), (2, 3), (0, 4), (4, 5), (5, 6), (6, 7)]
A = 2 * np.eye(8)
for i, j in EDGES:
    A[i, j] = A[j, i] = 1
assert np.allclose(np.linalg.det(A), 1) and np.linalg.eigvalsh(A).min() > 0
for i in range(8):
    for j in range(i):
        touch = np.allclose(math.dist(PLACES[i], PLACES[j]), 1)
        assert touch == ((j, i) in EDGES) and math.dist(PLACES[i], PLACES[j]) > 0.99

ALT = ("Above a graph with eight vertices: a row of seven, and one more over the third vertex from the left. Each vertex has the number 2. "
       "Below eight balls in the same places. Two balls touch in a point where the graph has an edge.")


@figure("g9-exot-e8", size=(FULL * 0.9, 2.9), panels=2, cols=1, share=True, alt=ALT)
def e8(a, b):
    a.view(-3.4, 5.4, -0.55, 1.5)
    b.view(-3.4, 5.4, -0.6, 1.6)
    for i, j in EDGES:
        a.segment(PLACES[i], PLACES[j], width=1.2)
    for i, (x, y) in enumerate(PLACES):
        a.point((x, y), color="series1", r=2.8)
        a.label((x, y), "2", pos="right" if i == 1 else "below", gap=5)
    t = np.linspace(0, math.pi, 31)
    for i, (x, y) in enumerate(PLACES):
        c = "series2" if (x + y) % 2 else "series1"
        b.circle((x, y), 0.5, color=c, width=1.1, fill=tint(c, 0.8))
        b.path(np.stack([x + 0.5 * np.cos(t), y - 0.14 * np.sin(t)], axis=1), color=c, width=0.7)
        b.path(np.stack([x + 0.5 * np.cos(t), y + 0.14 * np.sin(t)], axis=1), color=c, width=0.5, dash="dashed")
    for i, j in EDGES:
        b.point(((PLACES[i][0] + PLACES[j][0]) / 2, (PLACES[i][1] + PLACES[j][1]) / 2), color="ink", r=2.0)

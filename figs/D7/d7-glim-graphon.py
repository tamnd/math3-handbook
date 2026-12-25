"""D7, Chapter 11, fig:glim-graphon. A graph with five vertices, its adjacency matrix and its graphon.

The program checks the two densities of the first question of the section.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import frame, shade, triangle_density  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

EDGES = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
A = [[int((i, j) in EDGES or (j, i) in EDGES) for j in range(1, 6)] for i in range(1, 6)]
assert triangle_density(A) == 6 / 125 and sum(sum(row) ** 2 for row in A) == 22
AT = {1: (0.6, 4.2), 2: (0.6, 1.4), 3: (2.6, 2.8), 4: (4.6, 3.6), 5: (4.6, 1.2)}

ALT = ("Left: a graph with a triangle 1, 2, 3, an edge from 3 to 4 and an edge from 4 to 5. Middle: the matrix with "
       "five rows and columns of zeros and ones. Right: a square with an axis x down and an axis y to the right, cut "
       "into 25 blocks. The blocks at the places of the ones are black, and the diagonal is white.")


@figure("d7-glim-graphon", size=(FULL, 2.0), panels=3, alt=ALT)
def draw(a, b, c):
    for i, j in EDGES:
        a.segment(AT[i], AT[j])
    for i, p in AT.items():
        a.point(p, str(i), pos={1: "left", 2: "left", 3: "below", 4: "above", 5: "below"}[i], r=2.2)
    for t in (a, b):
        t.view(0, 5, 0, 5)
    for i in range(5):
        b.label((0, 4.5 - i), str(i + 1), pos="left", size="footnotesize", color="muted")
        b.label((i + 0.5, 5), str(i + 1), pos="above", size="footnotesize", color="muted")
        for j in range(5):
            b.label((j + 0.5, 4.5 - i), str(A[i][j]), pos="center", color="ink" if A[i][j] else "muted")
    frame(b, 0, 5, 0, 5)
    shade(c, A, 0, 5, 5)
    c.label((0, 5), "0", pos="above left", size="footnotesize")
    c.label((0, 0), "1", pos="left", size="footnotesize")
    c.label((5, 5), "1", pos="above", size="footnotesize")
    c.label((0, 2.5), "x", pos="left")
    c.label((2.5, 5), "y", pos="above")

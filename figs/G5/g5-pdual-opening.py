"""G5, Chapter 11, fig:pdual-opening. The torus with 7 vertices and its dual hexagons.

The point (x, y) of the triangular lattice sits at P(x, y) = (x + y/2, y sqrt(3)/2) and has the label (x + 3y) mod 7.
The triangles are the up triangles (x, y), (x+1, y), (x, y+1) and the down triangles (x+1, y), (x, y+1), (x+1, y+1).
The patch has the rows y = 0, ..., 3, with x from -floor(y/2) to 5 - floor(y/2), so that it is almost a rectangle.
The dual graph joins the centres of two triangles that share an edge; the hexagon of the centres of the six
triangles round the vertex (1, 2), which has the label 0, is shaded. The program checks that the six neighbours of
each vertex have six different labels, so that the quotient has 7 vertices, 21 edges and 14 triangles, that each
label of the patch is in 0, ..., 6, and that the shaded vertex has the label 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def lab(x, y):
    return (x + 3 * y) % 7


def P(x, y):
    return np.array([x + y / 2, y * math.sqrt(3) / 2])


STEPS = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
assert sorted((dx + 3 * dy) % 7 for dx, dy in STEPS) == [1, 2, 3, 4, 5, 6]
EDGES = {frozenset({0, (dx + 3 * dy) % 7}) for dx, dy in STEPS}
assert len({frozenset({(a + d) % 7, a}) for a in range(7) for d in range(1, 7)}) == 21
assert 7 - 21 + 14 == 0

PTS = {(x, y) for y in range(4) for x in range(-(y // 2), 6 - (y // 2))}
UP = [((x, y), (x + 1, y), (x, y + 1)) for (x, y) in PTS]
DOWN = [((x + 1, y), (x, y + 1), (x + 1, y + 1)) for (x, y) in PTS]
TRIS = [t for t in UP + DOWN if all(v in PTS for v in t)]


def centre(t):
    return sum(P(*v) for v in t) / 3


DUAL = [(centre(s), centre(t)) for i, s in enumerate(TRIS) for t in TRIS[i + 1:] if len(set(s) & set(t)) == 2]
HUB = (1, 2)
assert lab(*HUB) == 0
ROUND = [t for t in TRIS if HUB in t]
assert len(ROUND) == 6
HEX = sorted((centre(t) for t in ROUND), key=lambda q: math.atan2(*(q - P(*HUB))[::-1]))

ALT = ("A patch of a triangular grid of four rows. Each grid point carries a number from 0 to 6, and points with "
       "the same number are the same point of the torus. Each vertex has six neighbours with six different "
       "numbers. A second graph in the accent colour has a dot in each triangle and joins the dots of two "
       "triangles that share an edge, so that it cuts the plane into hexagons. The hexagon round one vertex 0 is "
       "shaded.")


@figure("g5-pdual-opening", size=(FULL * 0.8, 2.3), alt=ALT)
def plot(c):
    c.region(HEX, color="accent", k=0.7)
    for t in TRIS:
        c.polygon([P(*v) for v in t], color="muted", width=0.6)
    for p, q in DUAL:
        c.segment(p, q, color="accent", width=1.0)
    for t in TRIS:
        c.point(centre(t), color="accent", r=1.2)
    for v in PTS:
        c.point(P(*v), r=1.6)
        c.label(P(*v), str(lab(*v)), pos="above right", size="footnotesize", halo=True, gap=1.5)
    c.view(-1.0, 6.0, -0.35, 2.95)

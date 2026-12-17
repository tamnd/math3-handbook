"""G3, Chapter 10, fig:ggb-triangulation.

Left: the square [0, 2 pi]^2 cut into 6 x 4 rectangles, each cut into two triangles by the diagonal from its lower
left to its upper right corner. The arrows on the sides show the gluing: left to right, bottom to top. Right: the
images of the 48 triangles on the torus x(u, v) = ((A + R cos v) cos u, (A + R cos v) sin u, R sin v) with A = 1
and R = 0.45. The marked triangle lies in the lower right corner of the square. Its three neighbours are the triangle
across its diagonal, the triangle across its lower side, which is at the top of the square, and the triangle across
the right side of the square, which is at the left side.

The method: the program builds the triangles as triples of grid points mod (6, 4), checks the counts V = 24, E = 72,
F = 48 and that each edge lies in exactly two triangles, and finds the three neighbours of the marked triangle as
the triangles that share an edge with it. On the torus each triangle is drawn as 16 small triangles of the images of
a finer grid, and each edge as the image of its segment.
"""

import math

import numpy as np

from g3kit import Scene
from ggbkit import draw_mesh
from mhb.figlib import FULL, figure

M, N = 6, 4
A, R = 1.0, 0.45


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


# each triangle as three points of the square, with the vertex numbers mod (M, N)
TRI = []
for i in range(M):
    for j in range(N):
        TRI.append([(i, j), (i + 1, j), (i + 1, j + 1)])
        TRI.append([(i, j), (i + 1, j + 1), (i, j + 1)])


def key(p):
    return (p[0] % M, p[1] % N)


def tri_edges(t):
    return [frozenset((key(t[a]), key(t[(a + 1) % 3]))) for a in range(3)]


count = {}
for t in TRI:
    for e in tri_edges(t):
        count[e] = count.get(e, 0) + 1
assert len({key(p) for t in TRI for p in t}) == 24 and len(count) == 72 and len(TRI) == 48
assert all(n == 2 for n in count.values())
MARK = TRI.index([(5, 0), (6, 0), (6, 1)])
NEIGH = [n for n, t in enumerate(TRI) if n != MARK and set(tri_edges(t)) & set(tri_edges(TRI[MARK]))]
assert len(NEIGH) == 3
STEP = 2 * math.pi / np.array([M, N])
ALT = ("Two panels. Left: a square divided into a 6 by 4 grid of rectangles, each cut by a diagonal into two "
       "triangles; arrows on opposite sides show that they are glued. One triangle in the lower right corner is "
       "marked in one colour, and its three neighbours in another: one next to it, one at the top right and one at "
       "the lower left of the square. Right: a torus covered by the same "
       "triangles, curved, with the same four triangles marked.")


def fill(n):
    return "series1" if n == MARK else ("series2" if n in NEIGH else None)


@figure("g3-ggb-triangulation", size=(FULL * 0.9, 2.2), panels=2, ratios=(1.0, 1.25), view=(-15, 32), share=False, alt=ALT)
def triangulation(a, b):
    a.camera = None
    for n, t in enumerate(TRI):
        pts = [tuple(np.array(p) * STEP) for p in t]
        if fill(n):
            a.region(pts, color=fill(n), k=0.35 if n == MARK else 0.6)
        a.path(pts, color="ink", width=0.4, closed=True)
    two = 2 * math.pi
    for x in (0, two):
        a.arrow((x, two / 2 - 0.25), (x, two / 2 + 0.35), width=0.8)
    for y in (0, two):
        a.arrow((two / 2 - 0.6, y), (two / 2, y), width=0.8)
        a.arrow((two / 2 - 0.15, y), (two / 2 + 0.45, y), width=0.8)
    a.label((two / 2, 0), "u", pos="below")
    a.label((0, two / 2), "v", pos="left")

    s = Scene(b)
    k = 4
    for n, t in enumerate(TRI):
        P = [np.array(p, float) * STEP for p in t]
        small, V = [], []
        for i in range(k + 1):
            for j in range(k + 1 - i):
                q = P[0] + (P[1] - P[0]) * i / k + (P[2] - P[0]) * j / k
                V.append(torus(*q))
        idx = {}
        c = 0
        for i in range(k + 1):
            for j in range(k + 1 - i):
                idx[(i, j)] = c
                c += 1
        for i in range(k):
            for j in range(k - i):
                small.append([idx[(i, j)], idx[(i + 1, j)], idx[(i, j + 1)]])
                if i + j < k - 1:
                    small.append([idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]])
        draw_mesh(s, np.array(V), np.array(small), color=fill(n) or "muted", k=(0.35, 0.7) if fill(n) else (0.1, 0.35))
        for e in range(3):
            p, q = P[e], P[(e + 1) % 3]
            s.curve([torus(*(p + (q - p) * x)) for x in np.linspace(0, 1, 9)], color="ink", width=0.4, bias=0.08)
    s.draw()

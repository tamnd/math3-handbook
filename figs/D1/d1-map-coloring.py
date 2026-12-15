"""D1, Chapter 13, fig:map-coloring. A map of eleven countries, colored, and its graph.

The countries are the Voronoi cells of eleven seed points in a rectangle: the cell of a seed is the set of points
nearer to it than to any other seed. The method: the program clips the rectangle by one half plane for each other
seed, joins two countries when their cells share a border of positive length, finds the chromatic number of that
graph by trying all colorings (it is 4, because the graph contains a wheel with an odd rim), and colors the map with
the first coloring that it finds. Panel (b) draws a vertex at each seed and an edge across each shared border.
"""

import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d1color import FILLS, adjacency, proper, vertex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W, H = 4.0, 3.0
SEEDS = [(0.55, 0.6), (1.6, 0.45), (2.85, 0.7), (3.6, 1.55), (0.45, 1.75), (1.35, 1.45), (2.2, 1.6),
         (0.9, 2.6), (2.0, 2.45), (3.1, 2.5), (2.75, 1.25)]


def clip(poly, a, b):
    """The part of the convex polygon poly where a . x <= b."""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = np.asarray(poly[i]), np.asarray(poly[(i + 1) % n])
        fp, fq = a @ p - b, a @ q - b
        if fp <= 0:
            out.append(tuple(p))
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append(tuple(p + t * (q - p)))
    return out


CELLS = []
for i, s in enumerate(SEEDS):
    poly = [(0, 0), (W, 0), (W, H), (0, H)]
    for j, t in enumerate(SEEDS):
        if i != j:
            s_, t_ = np.asarray(s), np.asarray(t)
            poly = clip(poly, t_ - s_, (t_ @ t_ - s_ @ s_) / 2)
    CELLS.append(poly)


def shared(i, j) -> bool:
    """Cells i and j share a border of positive length: two corners of cell i lie on the bisector of i and j."""
    s, t = np.asarray(SEEDS[i]), np.asarray(SEEDS[j])
    a, b = t - s, (t @ t - s @ s) / 2
    on = [p for p in CELLS[i] if abs(a @ np.asarray(p) - b) < 1e-9]
    return len(on) >= 2 and np.linalg.norm(np.asarray(on[0]) - np.asarray(on[1])) > 1e-6


N = len(SEEDS)
EDGES = [(i, j) for i in range(N) for j in range(i + 1, N) if shared(i, j)]
assert all(shared(j, i) for i, j in EDGES)
ADJ = adjacency(range(N), EDGES)


def colorings(k):
    for col in itertools.product(range(1, k + 1), repeat=N):
        if col[0] == 1 and proper(EDGES, dict(enumerate(col))):
            yield dict(enumerate(col))


RIM = [1, 5, 8, 9, 10]                  # the neighbours of country 6 form a 5-cycle: a wheel with an odd rim
assert ADJ[6] == set(RIM) and all(RIM[(k + 1) % 5] in ADJ[RIM[k]] for k in range(5))
CHI = next(k for k in range(1, 6) if any(True for _ in colorings(k)))
assert CHI == 4, CHI
COL = next(colorings(4))
assert abs(sum(0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(c, c[1:] + c[:1]))) for c in CELLS) - W * H) < 1e-9

ALT = ("Two panels. (a) A rectangle cut into eleven countries with straight borders, each country filled with one of "
       "four colors and the color number written in it; countries that share a border have different colors. "
       "(b) The same countries drawn faintly, with a vertex in each country and an edge across each shared border; "
       f"the graph has {len(EDGES)} edges, and each vertex carries the color of its country.")


def centroid(poly):
    return tuple(np.mean(np.asarray(poly), axis=0))


@figure("d1-map-coloring", size=(FULL, 2.2), panels=2, alt=ALT)
def map_coloring(a, b):
    for i, cell in enumerate(CELLS):
        a.polygon(cell, fill=FILLS[COL[i]], color="ink", width=0.8)
        a.label(SEEDS[i], str(COL[i]), pos="center", size="footnotesize")
    a.caption = "a map in four colors"
    for cell in CELLS:
        b.polygon(cell, color="light", width=0.5)
    for i, j in EDGES:
        b.segment(SEEDS[i], SEEDS[j], color="ink", width=0.8)
    for i in range(N):
        vertex(b, SEEDS[i], COL[i], r=0.15)
    b.caption = "its graph"

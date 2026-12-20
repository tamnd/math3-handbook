"""C5, Chapter 7, fig:kmc-voronoi. Sixty points uniform in the rectangle [0, 6] x [0, 4] (seed 20261226) and three
centres c_1 = (1.5, 1), c_2 = (4.5, 1.5), c_3 = (2.5, 3.2). The three Voronoi cells are the parts of the rectangle
nearest to each centre; their borders lie on the perpendicular bisectors of the pairs of centres. Each point has
the mark of its cell, and a hollow square marks the mean of the points of each cell. The program checks the counts
20, 25 and 15, the cost 89.5946 of the cells about the centres and the smaller cost 81.0678 about the means, and
that each point lies in the polygon of its cell."""

import numpy as np

from _kmc import Rng, assign, mark, means, voronoi_cell, wcss
from mhb.figlib import WIDE, figure

r = Rng(20261226)
X = np.array([[6 * r.float(), 4 * r.float()] for _ in range(60)])
C = np.array([[1.5, 1.0], [4.5, 1.5], [2.5, 3.2]])
LAB, _ = assign(X, C)
assert np.bincount(LAB).tolist() == [20, 25, 15]
assert round(wcss(X, LAB, C), 4) == 89.5946 and round(wcss(X, LAB), 4) == 81.0678
MEANS = means(X, LAB, C)
BOX = (0, 6, 0, 4)
CELLS = [voronoi_cell(C, j, BOX) for j in range(3)]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def inside(poly, p):
    """p lies in the convex polygon, listed counterclockwise."""
    return all(cross(q - p0, p - p0) >= -1e-12 for p0, q in zip(poly, poly[1:] + poly[:1]))


assert all(inside(CELLS[j], x) for x, j in zip(X, LAB))
assert abs(sum(0.5 * abs(sum(cross(p, q) for p, q in zip(P, P[1:] + P[:1]))) for P in CELLS) - 24) < 1e-9

ALT = ("A rectangle cut into three convex cells by straight borders. Each cell holds one large dot, its centre: "
       "lower left, lower right and top. The sixty points carry the mark of their cell: 20 filled dots in the lower "
       "left cell, 25 hollow dots in the right cell, 15 crosses in the top cell. A small hollow square in each cell "
       "marks the mean of its points, a little away from the centre.")


@figure("c5-kmc-voronoi", size=(WIDE, 2.9), alt=ALT)
def voronoi(c):
    for P in CELLS:
        c.polygon([tuple(p) for p in P], color="muted", width=0.6)
    for x, j in zip(X, LAB):
        mark(c, x, j, s=0.045, r=1.3)
    for j, (m, q) in enumerate(zip(C, MEANS)):
        c.point(tuple(m), color="ink", r=2.2)
        c.label(tuple(m), rf"c_{j + 1}", pos="below right" if j < 2 else "above right", halo=True)
        x, y = q
        d = 0.07
        c.polygon([(x - d, y - d), (x + d, y - d), (x + d, y + d), (x - d, y + d)], color="ink", width=0.6)

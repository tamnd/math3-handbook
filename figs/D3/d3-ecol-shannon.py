"""D3, Chapter 6, fig:ecol-shannon. The Shannon triangle: three vertices, each pair joined by two parallel edges.

Each vertex has degree 4, and every two of the six edges share an end, so the six edges need six colors, which is
3Δ/2. The method: the program lists the six edges as pairs with a copy number, checks that every two of them share an
end, and gives them the colors 1 to 6.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import ring  # noqa: E402

from mhb.figlib import figure  # noqa: E402

POS = ring(3, 0.9, start=90.0)
EDGES = [(u, v, s) for u, v in ((0, 1), (1, 2), (2, 0)) for s in (1, -1)]
assert all(set(e[:2]) & set(f[:2]) for e, f in combinations(EDGES, 2))
assert all(sum(v in e[:2] for e in EDGES) == 4 for v in range(3))

ALT = ("Three dots x, y, z at the corners of a triangle. Each two dots are joined by two curved edges that bulge "
       "apart, six edges in all, and the edges carry the numbers 1 to 6.")


def bezier(p, q, bend):
    dx, dy = q[0] - p[0], q[1] - p[1]
    m = ((p[0] + q[0]) / 2 - bend * dy, (p[1] + q[1]) / 2 + bend * dx)
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in [i / 40 for i in range(41)]]
    return pts


@figure("d3-ecol-shannon", size=(2.0, 1.8), alt=ALT)
def shannon(c):
    for i, (u, v, s) in enumerate(EDGES):
        pts = bezier(POS[u], POS[v], 0.22 * s)
        c.path(pts)
        c.label(pts[20], str(i + 1), pos="center", halo=True, size="small")
    for p, name, where in zip(POS, "xyz", ("above", "below left", "below right")):
        c.point(p, name, pos=where, r=2.4)

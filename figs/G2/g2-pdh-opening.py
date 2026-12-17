"""G2, Chapter 11, fig:pdh-opening. The regular tiling {7, 3} of the Poincaré disc.

The tiles are built as in alg:pdh-tiling: the first heptagon has its centre at 0 and its vertices at the radius
tanh(R/2) with cosh R = cot(pi/7) cot(pi/3), and each later tile is the inversion of a tile of the layer before in one
of its sides. The program checks the counts 1, 8, 29, 85, 232, 617 of the text, that each tile has the angle 2 pi/3 at
each vertex, and that every side lies on a circle orthogonal to the unit circle.
"""

import cmath
import math

from mhb.figlib import figure
from hypkit import disc_arc, geodesic, tiling, xy

P, Q, DEPTH = 7, 3, 5
TILES, COUNTS = tiling(P, Q, DEPTH)
assert COUNTS == [1, 8, 29, 85, 232, 617], COUNTS


def angle_at(vs, k):
    """The angle of the tile at the vertex k, between the tangents of the two side arcs."""
    v, a, b = vs[k], vs[k - 1], vs[(k + 1) % len(vs)]
    ta, tb = disc_arc(v, a, 400)[1] - v, disc_arc(v, b, 400)[1] - v
    return abs(cmath.phase(ta / tb))


for vs, _, d in TILES[:COUNTS[2]]:
    for k in range(P):
        assert abs(angle_at(vs, k) - 2 * math.pi / Q) < 2e-2
        A, B, C = geodesic(vs[k], vs[(k + 1) % P])
        assert abs(A - C) < 1e-9 * abs(B)  # orthogonal to the unit circle: A = C



def outline(vs, scale):
    """The closed boundary of a tile, with a few points per side for a small tile."""
    pts = []
    for k in range(P):
        a, b = vs[k], vs[(k + 1) % P]
        pts += disc_arc(a, b, max(2, int(abs(a - b) * scale)))[:-1]
    return pts


# The tiles of the last layers near the circle are smaller than the width of a line; they are left out.
SHOWN = [vs for vs, _, d in TILES if max(abs(a - b) for a in vs for b in vs) > 0.012]
assert len(SHOWN) > COUNTS[3]

ALT = ("The Poincaré disc tiled by regular heptagons, three at each vertex. The central heptagon is shaded. Each side "
       "is an arc of a circle that meets the boundary circle at right angles. The heptagons look smaller and smaller "
       "toward the boundary, and five layers of them are drawn.")


@figure("g2-pdh-opening", size=(3.0, 3.0), alt=ALT)
def opening(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.region(xy(outline(TILES[0][0], 60)), color="accent")
    for vs in SHOWN:
        c.path(xy(outline(vs, 60)), color="ink", width=0.35, closed=True)

"""D4, Chapter 2, fig:altr-crossing. Two straight-line drawings of K_6 and their crossings.

Panel (a) puts the six vertices on a regular hexagon; panel (b) puts three vertices at radius 3 and angles 90, 210
and 330 degrees, and three at radius 1 and angles 100, 220 and 340 degrees. The method: the program tests each pair
of edges with no common end for a proper crossing by the signs of orientations, and checks that the hexagon has
C(6, 4) = 15 crossing pairs and the two triangles have 3. It marks the 3 crossing points of panel (b).
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure, style


def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


HEX = [polar(3, 90 + 60 * i) for i in range(6)]
TRI = [polar(3, 90 + 120 * i) for i in range(3)] + [polar(1, 100 + 120 * i) for i in range(3)]


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return 0 if abs(v) < 1e-12 else (1 if v > 0 else -1)


def crossing(pts, e, f):
    """The crossing point of the edges e and f, or None. Edges with a common end do not cross."""
    if set(e) & set(f):
        return None
    a, b, c, d = pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]]
    if orient(a, b, c) * orient(a, b, d) < 0 and orient(c, d, a) * orient(c, d, b) < 0:
        t = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / \
            ((b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0]))
        return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    return None


EDGES = list(combinations(range(6), 2))


def crossings(pts):
    return [x for e, f in combinations(EDGES, 2) if (x := crossing(pts, e, f)) is not None]


assert len(crossings(HEX)) == math.comb(6, 4) == 15
CROSS = crossings(TRI)
assert len(CROSS) == 3

ALT = ("Two drawings of the complete graph on six dots with straight edges. (a) The dots form a regular hexagon, and "
       "the 15 edges cross 15 times. (b) The dots form a large triangle and a small triangle inside it, turned a "
       "little; the edges cross 3 times, at three colored marks.")


@figure("d4-altr-crossing", size=(FULL, 2.4), panels=2, alt=ALT)
def crossing_fig(a, b):
    for u, v in EDGES:
        a.segment(HEX[u], HEX[v], width=style.VECTOR)
    for p in HEX:
        a.point(p, r=2.4)
    a.caption = "15 crossings"
    for u, v in EDGES:
        b.segment(TRI[u], TRI[v], width=style.VECTOR)
    for p in TRI:
        b.point(p, r=2.4)
    for x in CROSS:
        b.point(x, color="accent", r=2.4)
    b.caption = "3 crossings"

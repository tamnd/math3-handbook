"""D1, Chapter 7, fig:gf-triangulations. The fourteen triangulations of a hexagon.

A triangulation of a convex polygon cuts it into triangles by diagonals that do not cross. The method: the program
lists the triangulations of a convex polygon with vertices 0, ..., m by the recursion of the text (the side from 0
to m lies in one triangle, with a third vertex k), checks that a polygon with n + 2 vertices has C_n of them for
n = 1 to 6, and checks that each triangulation of the hexagon has 3 diagonals and 4 triangles.
"""

import math

from mhb.figlib import WIDE, figure, style, tint


def tri(vs):
    """The triangulations of the convex polygon with vertices vs, as lists of triangles."""
    if len(vs) < 3:
        return [[]]
    a, b = vs[0], vs[-1]
    out = []
    for i in range(1, len(vs) - 1):
        for left in tri(vs[:i + 1]):
            for right in tri(vs[i:]):
                out.append(left + right + [(a, vs[i], b)])
    return out


assert [len(tri(list(range(n + 2)))) for n in range(1, 7)] == [1, 2, 5, 14, 42, 132]
T = tri(list(range(6)))
assert len(T) == 14 and all(len(t) == 4 for t in T)


def diagonals(t):
    es = set()
    for tr in t:
        for p, q in ((tr[0], tr[1]), (tr[1], tr[2]), (tr[0], tr[2])):
            if (q - p) % 6 not in (1, 5):
                es.add((min(p, q), max(p, q)))
    return sorted(es)


assert all(len(diagonals(t)) == 3 for t in T)

R, GAP = 0.36, 0.95
ALT = ("Fourteen small hexagons in two rows of seven. In each hexagon three diagonals that do not cross cut it into "
       "four triangles; no two hexagons are cut in the same way.")


@figure("d1-triangulations", size=(WIDE, 1.85), alt=ALT)
def triangulations(c):
    for k, t in enumerate(T):
        cx, cy = (k % 7) * GAP, -(k // 7) * GAP
        v = [(cx + R * math.cos(math.radians(90 + 60 * j)), cy + R * math.sin(math.radians(90 + 60 * j)))
             for j in range(6)]
        c.polygon(v, color="ink", width=style.VECTOR, fill=tint("accent", 0.9))
        for p, q in diagonals(t):
            c.segment(v[p], v[q], color="accent", width=style.VECTOR)

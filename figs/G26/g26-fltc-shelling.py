"""G26, Chapter 4, fig:fltc-shelling. Six steps of a shelling of the cube [-1, 1]^3.

The order is z+, x+, y+, x-, y-, z-. The cube is drawn flat: the vertex (x, y, 1) goes to (x, y) and the vertex
(x, y, -1) goes to (3x, 3y). So z+ is the small square, x+, y+, x-, y- are the four trapezoids, and z- is the
outside of the large square, drawn as a frame. The program finds the edges where each new facet meets the earlier
ones from the vertices of the cube, checks that there are 0, 1, 2, 2, 3, 4 of them, and checks that they form a path
in steps 2 to 5 and the whole boundary of z- in step 6.
"""

from itertools import product
from math import atan2

from mhb.figlib import FULL, figure

VERTS = list(product((-1, 1), repeat=3))
EDGES = [(p, q) for p in VERTS for q in VERTS if p < q and sum(a != b for a, b in zip(p, q)) == 1]
assert len(EDGES) == 12

ORDER = [(2, 1, "z_+"), (0, 1, "x_+"), (1, 1, "y_+"), (0, -1, "x_-"), (1, -1, "y_-"), (2, -1, "z_-")]


def facet(k, s):
    return {v for v in VERTS if v[k] == s}


def contact(j):
    """The edges of the j-th facet that lie in an earlier facet."""
    new = facet(*ORDER[j][:2])
    old = [facet(*ORDER[i][:2]) for i in range(j)]
    return [(p, q) for p, q in EDGES if p in new and q in new and any(p in f and q in f for f in old)]


CONTACT = [contact(j) for j in range(6)]
assert [len(c) for c in CONTACT] == [0, 1, 2, 2, 3, 4]


def is_path(edges):
    deg = {}
    for p, q in edges:
        deg[p] = deg.get(p, 0) + 1
        deg[q] = deg.get(q, 0) + 1
    # a forest with all degrees at most 2 and with one more vertex than edges is a path
    return max(deg.values()) <= 2 and len(deg) == len(edges) + 1 and connected(edges)


def connected(edges):
    seen, todo = set(), [edges[0][0]]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(q if p == v else p for p, q in edges if v in (p, q))
    return all(p in seen and q in seen for p, q in edges)


assert all(is_path(CONTACT[j]) for j in range(1, 5))
assert set(CONTACT[5]) == {(p, q) for p, q in EDGES if p[2] == q[2] == -1}


def flat(v):
    x, y, z = v
    return (x, y) if z == 1 else (3 * x, 3 * y)


def region_of(j):
    """The polygons that show the j-th facet in the flat drawing."""
    k, s, _ = ORDER[j]
    if (k, s) == (2, -1):
        R = 3.6
        out = [(3, 3), (-3, 3), (-3, -3), (3, -3)]
        big = [(R, R), (-R, R), (-R, -R), (R, -R)]
        # one polygon with a hole: the large frame around, then the square back the other way
        return [big + [big[0]] + [out[0]] + out[::-1] + [out[0]]]
    # put the four vertices in cyclic order around their centre
    xy = [flat(v) for v in facet(k, s)]
    cx, cy = sum(p[0] for p in xy) / 4, sum(p[1] for p in xy) / 4
    return [sorted(xy, key=lambda p: atan2(p[1] - cy, p[0] - cx))]


ALT = ("Six panels in two rows of three. Each panel shows the cube drawn flat: a small square inside a large square, "
       "joined at the corners, so that the small square, four trapezoids and the outside of the large square are the "
       "six facets. In panel 1 the small square is dark. In panels 2 to 5 the right, top, left and bottom trapezoid "
       "are dark in turn, the earlier facets are light, and the sides of the dark trapezoid that touch the light part "
       "are thick: 1, 2, 2 and 3 sides that form a path. In panel 6 a frame outside the large square is dark, and all "
       "four sides of the large square are thick.")


@figure("g26-fltc-shelling", size=(FULL, 3.4), panels=6, cols=3, alt=ALT)
def shelling(*cs):
    for j, c in enumerate(cs):
        c.view(-4.0, 4.0, -4.9, 3.9)
        for i in range(j):
            for poly in region_of(i):
                c.region(poly, color="accent", k=0.82)
        for poly in region_of(j):
            c.region(poly, color="accent", k=0.35)
        for p, q in EDGES:
            c.segment(flat(p), flat(q), color="ink", width=0.5)
        for p, q in CONTACT[j]:
            c.segment(flat(p), flat(q), color="ink", width=2.0)
        c.label((0, -4.45), ORDER[j][2], pos="center")

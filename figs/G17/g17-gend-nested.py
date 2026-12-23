"""G17, Chapter 5, fig:gend-nested.

Left: the Cayley graph of Z/2 * Z/3, with triangles for the generator of order 3 and single edges for c. A short bar
crosses each c-edge: the narrow cut there. Right: the tree T' in the same places, with a vertex for each triangle and a
hollow vertex for each c-edge.
"""

import math

from mhb.figlib import FULL, figure

RADII = [0.0, 2.35, 4.15, 5.45]      # the distance of the triangles from the middle, by level
SIZE = [0.72, 0.6, 0.46, 0.36]       # the distance of a corner from the middle of its triangle
END = 6.35


def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


# a triangle is (level, angle); its corners are listed with the angle in which the c-edge leaves
TRI = [(0, 90.0)]
CEDGE = []       # pairs (corner, corner of the next triangle, or a point at the border)
CORNERS = {}


def corners(level, deg):
    c = polar(RADII[level], deg)
    first = deg if level == 0 else deg + 180
    return c, [(c[0] + SIZE[level] * math.cos(math.radians(first + 120 * i)),
                c[1] + SIZE[level] * math.sin(math.radians(first + 120 * i))) for i in range(3)]


todo = [(0, 90.0, 360.0)]
LINKS = []       # pairs of triangles, for the check
while todo:
    level, deg, wide = todo.pop(0)
    centre, cs = corners(level, deg)
    CORNERS[(level, deg)] = (centre, cs)
    out = [(cs[i], 90.0 + 120 * i, 120.0) for i in range(3)] if level == 0 else \
        [(cs[1], deg - wide / 4, wide / 2), (cs[2], deg + wide / 4, wide / 2)]
    for corner, d, w in out:
        if level + 1 < len(RADII):
            CEDGE.append((corner, corners(level + 1, d)[1][0], (level, deg), (level + 1, d)))
            LINKS.append(((level, deg), (level + 1, d)))
            todo.append((level + 1, d, w))
        else:
            CEDGE.append((corner, polar(END, d), (level, deg), None))
assert len(CORNERS) == 1 + 3 + 6 + 12 and len(LINKS) == len(CORNERS) - 1
assert all(sum(t in e[2:] for e in CEDGE) == 3 for t in CORNERS)      # three c-edges at each triangle
ALT = ("Left: triangles in the form of a tree. An edge leads from each corner of a triangle to a corner of another "
       "triangle, and a short coloured bar crosses each of these edges. Right: a tree in the same places. Filled points "
       "with three edges stand for the triangles, and hollow points in the middle of the edges have two edges.")


@figure("g17-gend-nested", size=(FULL, 2.7), panels=2, share=True, alt=ALT)
def nested(a, b):
    for canvas in (a, b):
        canvas.view(-END, END, -END, END)
    for p, q, t, u in CEDGE:
        a.path([p, q], color="ink", width=0.7)
        if u:
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            n = math.dist(p, q)
            d = ((p[1] - q[1]) / n * 0.42, (q[0] - p[0]) / n * 0.42)
            a.path([(m[0] - d[0], m[1] - d[1]), (m[0] + d[0], m[1] + d[1])], color="accent", width=1.7)
            b.path([CORNERS[t][0], m, CORNERS[u][0]], color="ink", width=0.8)
            b.point(m, color="accent", hollow=True, r=1.8)
        else:
            b.path([CORNERS[t][0], q], color="ink", width=0.8)
    for centre, cs in CORNERS.values():
        a.path(cs, color="ink", width=0.9, closed=True)
        for p in cs:
            a.point(p, color="ink", r=1.0)
        b.point(centre, color="ink", r=2.0)

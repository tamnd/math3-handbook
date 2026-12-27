"""G16, Chapter 7, fig:delz-delzant. Five polygons with integer corners, three with the lattice condition.

At each corner the program finds the primitive edge vectors and their determinant. It asserts that all determinants
are 1 for the first three polygons, 2 at the marked corner of the fourth, and 3 at the marked corner of the fifth.
"""

import math

from mhb.figlib import figure, style

POLYGONS = ([(0, 0), (2, 0), (0, 2)], [(0, 0), (3, 0), (3, 2), (0, 2)], [(0, 0), (4, 0), (2, 2), (0, 2)],
            [(0, 2), (0, 0), (4, 0)], [(0, 0), (4, 2), (2, 4)])


def edge(p, q):
    """The primitive integer vector from p in the direction of q."""
    x, y = q[0] - p[0], q[1] - p[1]
    g = math.gcd(x, y)
    return x // g, y // g


def corner(poly, i):
    """The edge vectors at corner i, to the next and to the previous corner, and their determinant."""
    u, v = edge(poly[i], poly[(i + 1) % len(poly)]), edge(poly[i], poly[i - 1])
    return u, v, u[0] * v[1] - u[1] * v[0]


DETS = [[corner(p, i)[2] for i in range(len(p))] for p in POLYGONS]
assert all(d == 1 for row in DETS[:3] for d in row)
assert DETS[3][0] == 2 and DETS[3][1:] == [1, 1] and DETS[4][0] == 3

ALT = ("Five shaded polygons on dots of the integer lattice, with orange arrows from the corners along the sides. The "
       "first is a triangle with a right angle, the second a rectangle, the third a trapezoid with one slanted side. "
       "The fourth is a flat triangle with a red dot at its upper corner. The fifth is a slanted triangle with a red "
       "dot at its lower left corner.")


@figure("g16-delz-delzant", size=(5.3, 1.65), panels=5, ratios=(2.5, 3.5, 4.5, 4.5, 4.5), alt=ALT)
def draw(*panels):
    for n, (c, poly) in enumerate(zip(panels, POLYGONS)):
        wide, high = max(p[0] for p in poly), max(p[1] for p in poly)
        for x in range(wide + 1):
            for y in range(high + 1):
                c.point((x, y), color="muted", r=0.6)
        c.region(poly, color="series1", k=0.82)
        c.path(poly, color="series1", width=style.VECTOR, closed=True)
        for i, p in enumerate(poly):
            for v in corner(poly, i)[:2]:
                c.arrow(p, (p[0] + v[0], p[1] + v[1]), color="series2", width=1.2)
        if n > 2:
            c.point(poly[0], color="series5", r=2.4)
        c.view(-0.25, wide + 0.25, -0.25, 4.25)

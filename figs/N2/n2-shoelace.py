"""N2, Chapter 13, fig:green-shoelace.

The shoelace formula from a point outside the polygon. The pentagon with the corners (0, 0), (4, 0), (5, 3), (2, 5)
and (-1, 2), and the point o = (8, 2). (a) The triangles from o to the three far sides, with positive signed area
4, 13.5 and 9. (b) The triangles from o to the two near sides, with negative signed area -5 and -1.5.

The method: the program computes the signed area of each triangle (o, p_i, p_(i+1)) as half a determinant, checks
the signs and the values above, and checks that the sum, 20, equals the shoelace sum from the origin.
"""

from mhb.figlib import FULL, figure

P = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 2)]
O = (8, 2)


def tri(o, p, q):
    return ((p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])) / 2


EDGES = [(P[k], P[(k + 1) % 5]) for k in range(5)]
AREAS = [tri(O, p, q) for p, q in EDGES]
assert AREAS == [4, -5, -1.5, 13.5, 9]
POS = [e for e, a in zip(EDGES, AREAS) if a > 0]
NEG = [e for e, a in zip(EDGES, AREAS) if a < 0]
assert len(POS) == 3 and len(NEG) == 2
assert sum(AREAS) == 20 == sum(tri((0, 0), p, q) for p, q in EDGES)
ALT = ("Two panels with the same pentagon and a point o to its right, outside it. On the left, three shaded "
       "triangles join o to the bottom side, the upper left side and the left side of the pentagon; together they "
       "cover the pentagon and a region between the pentagon and o. On the right, two triangles in another colour "
       "join o to the two right sides of the pentagon, which face o; they cover exactly that extra region.")


def base(c):
    c.view(-1.8, 9.0, -0.9, 5.7)
    c.polygon(P, color="ink", width=1.2)
    c.point(O, r"\mathbf{o}", pos="right")


@figure("n2-shoelace", size=(FULL, 1.9), panels=2, alt=ALT)
def shoelace(a, b):
    for p, q in POS:
        a.region([O, p, q], color="series1", k=0.8, edge="series1", width=0.6)
    base(a)
    a.caption = r"positive: $4 + 13.5 + 9 = 26.5$"
    for p, q in NEG:
        b.region([O, p, q], color="series2", k=0.75, edge="series2", width=0.6)
    base(b)
    b.caption = r"negative: $-5 - 1.5 = -6.5$"

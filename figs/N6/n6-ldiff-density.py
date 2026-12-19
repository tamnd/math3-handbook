"""N6, Chapter 10, fig:ldiff-density. Densities of a triangle at four points.

E is the equilateral triangle with corners (0, 0), (1, 0) and (1/2, sqrt(3)/2). The points are the centre
(1/2, sqrt(3)/6), the midpoint (1/2, 0) of a side, the corner (0, 0) and the outer point (0.2, 0.55). The area of
E inside the disc B(x, r) is the area of the disc, drawn as a polygon with 720 corners, clipped to the triangle by
Sutherland and Hodgman's method; the ratio divides by the area of the polygon.

The program checks the ratios 1, 1/2, 1/6 and 0 at r = 0.05, and that the outer point has ratio 0 up to its
distance 0.102 from E.
"""

import math

from mhb.figlib import FULL, figure

S3 = math.sqrt(3)
TRI = [(0.0, 0.0), (1.0, 0.0), (0.5, S3 / 2)]
POINTS = [((0.5, S3 / 6), "series1"), ((0.5, 0.0), "series2"), ((0.0, 0.0), "series3"), ((0.2, 0.55), "series4")]
N = 720


def disc(c, r):
    return [(c[0] + r * math.cos(2 * math.pi * k / N), c[1] + r * math.sin(2 * math.pi * k / N)) for k in range(N)]


def area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def clip(poly, a, b):
    """The part of poly on the left of the line from a to b."""
    def side(p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        sp, sq = side(p), side(q)
        if sp >= 0:
            out.append(p)
        if sp * sq < 0:
            t = sp / (sp - sq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def ratio(c, r):
    poly = disc(c, r)
    full = area(poly)
    for a, b in zip(TRI, TRI[1:] + TRI[:1]):
        poly = clip(poly, a, b)
        if not poly:
            return 0.0
    return area(poly) / full


LIMITS = [1, 1 / 2, 1 / 6, 0]
assert all(abs(ratio(p, 0.05) - v) < 1e-9 for (p, _), v in zip(POINTS, LIMITS))
DIST = (0.55 - S3 * 0.2) / 2
assert round(DIST, 3) == 0.102 and ratio(POINTS[3][0], DIST - 1e-3) == 0 and ratio(POINTS[3][0], DIST + 0.02) > 0

RS = [0.005 * k for k in range(1, 141)]

ALT = ("Two panels. Left: an equilateral triangle, with four marked points and a small disc around each: the centre, "
       "the midpoint of the bottom side, the bottom left corner, and a point outside near the left side. Right: for "
       "each point, the part of its disc that lies in the triangle against the radius r. The four curves start at "
       "1, one half, one sixth and 0, and stay there for small r.")


@figure("n6-ldiff-density", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.3), aspect="auto", alt=ALT)
def density(a, b):
    a.aspect = "equal"
    a.region(TRI, color="muted", k=0.88)
    a.polygon(TRI, color="ink", width=0.9)
    for p, col in POINTS:
        a.circle(p, 0.15, color=col, width=0.9)
        a.point(p, color=col)
    a.label((0.5, 0.62), "E", pos="center")
    a.view(-0.2, 1.2, -0.2, 0.92)
    a.caption = r"$r = 0.15$"
    b.axes(0, 0.75, 0, 1.08, xlabel="r", ylabel="", xticks=[0.25, 0.5], yticks=[1 / 6, 0.5, 1],
           yticklabels=[r"\tfrac16", r"\tfrac12", "1"], over=0.06)
    for p, col in POINTS:
        b.path([(r, ratio(p, r)) for r in RS], color=col, width=1.1)
    b.caption = r"$m(E \cap B(x, r)) / m(B(x, r))$"

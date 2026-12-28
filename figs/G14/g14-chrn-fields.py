"""G14, Chapter 13, fig:chrn-fields. Curves of the fields of a diagonal matrix and of a nilpotent matrix on P^2."""

from fractions import Fraction as Q
from math import exp, sqrt

from mhb.figlib import FULL, figure


# Left: the matrix diag(0, 1, 2). The curves are t -> (x0 : x1 e^t : x2 e^(2t)) in the triangle x0, x1, x2 > 0.
CORNERS = [(0.0, 0.0), (4.6, 0.0), (2.3, 3.9)]


def place(x):
    s = sum(x)
    return tuple(sum(xi * p[j] for xi, p in zip(x, CORNERS)) / s for j in (0, 1))


def flow(m, t):
    """The curve x1^2 = m x0 x2."""
    return (1.0, sqrt(m) * exp(t), exp(2 * t))


# Right: x0' = x1, x1' = x2, x2' = 0. In u = x1/x0, v = x2/x0 the field is (v - u^2, -uv), zero only at the origin.
def field(u, v):
    return v - u * u, -u * v


for u, v in ((Q(1, 2), Q(3)), (Q(-2), Q(5, 7)), (Q(4, 3), Q(-1))):
    du, dv = field(u, v)
    # (u^2 - 2v)/v^2 is constant on the curves
    assert (2 * u * du - 2 * dv) * v * v - (u * u - 2 * v) * 2 * v * dv == 0
# the ideal (v - u^2, uv) is (v - u^2, u^3): 1, u, u^2 remain, so the multiplicity is 3
# at infinity x0 = 0: the field is zero only if x is an eigenvector of the nilpotent matrix, and that is (1 : 0 : 0)

ALT = ("Left: a triangle whose three corners are marked as zeros. Curves with arrows go from the corner at the lower left "
       "to the corner at the top. Right: one marked zero. Three ellipses above it touch a horizontal line there. "
       "Outside the ellipses two open curves touch the line at the same zero. "
       "The curves below the line go past the zero. All arrows at the line point to the left.")


def arrowhead(c, p, d, color):
    n = sqrt(d[0] ** 2 + d[1] ** 2)
    e = 0.09 / n
    c.arrow((p[0] - d[0] * e, p[1] - d[1] * e), (p[0] + d[0] * e, p[1] + d[1] * e), color=color, width=0.9)


@figure("g14-chrn-fields", size=(FULL, 2.6), alt=ALT)
def fields(c):
    n = 90
    for i, j in ((0, 1), (1, 2), (0, 2)):
        p, q = CORNERS[i], CORNERS[j]
        c.segment(p, q, color="series1", width=1.2)
        arrowhead(c, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (q[0] - p[0], q[1] - p[1]), "series1")
    for m in (0.35, 2.2, 14.0):
        c.curve([place(flow(m, -7 + 14 * k / n)) for k in range(n + 1)], color="series1", width=1.0)
        p, q = place(flow(m, -0.01)), place(flow(m, 0.01))
        arrowhead(c, p, (q[0] - p[0], q[1] - p[1]), "series1")
    for p in CORNERS:
        c.point(p, color="series2", r=2.8)
    x0, y0, half, top, low = 8.7, 1.45, 2.4, 2.45, -1.45

    def draw(pts, at):
        c.curve([(x0 + u, y0 + v) for u, v in pts], color="series1", width=1.0)
        for u, v in at:
            arrowhead(c, (x0 + u, y0 + v), field(u, v), "series1")

    # the curves u^2 = 2v + a v^2
    for a in (-3.0, -1.4, -0.85):
        vtop = -2 / a
        h = [vtop * (k / n) ** 2 * (3 - 2 * k / n) for k in range(n + 1)]
        r = [(sqrt(max(0.0, 2 * v + a * v * v)), v) for v in h]
        draw(r + [(-u, v) for u, v in reversed(r)], [(0.0, vtop)])
    for a in (-0.3, 0.6):
        vs = [2.0 * (k / n) ** 2 * top / 2 for k in range(n + 1)]
        r = [(sqrt(2 * v + a * v * v), v) for v in vs]
        r = [p for p in r if p[0] <= half]
        w = 0.75
        s = sqrt(2 * w + a * w * w)
        draw(r[::-1] + [(-u, v) for u, v in r], [(s, w), (-s, w)])
    for a in (2.0, 4.5):
        us = [half * (2 * k / n - 1) for k in range(n + 1)]
        # a v^2 + 2v - u^2 = 0 with v < 0
        r = [(u, (-1 - sqrt(1 + a * u * u)) / a) for u in us]
        draw([p for p in r if p[1] >= low], [(0.0, -2 / a)])
    draw([(half, 0.0), (-half, 0.0)], [(1.5, 0.0), (-1.5, 0.0)])
    c.point((x0, y0), color="series2", r=2.8)

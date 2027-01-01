"""G25, Chapter 3, fig:vebl-join. A point of the line AB is on a line from P to a point of U (lem:vebl-join)."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(p, q, r, s):
    k, m = line(p, q), line(r, s)
    d = k[0] * m[1] - k[1] * m[0]
    return ((k[1] * m[2] - k[2] * m[1]) / d, (k[2] * m[0] - k[0] * m[2]) / d)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def through(a, pts, ext=0.0, **kw):
    """Draw the segment that contains the given points of one line, a little longer at both ends."""
    pts = sorted((float(p[0]), float(p[1])) for p in pts)
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    u = (ext * (x1 - x0) / n, ext * (y1 - y0) / n)
    a.segment((x0 - u[0], y0 - u[1]), (x1 + u[0], y1 + u[1]), **kw)


def dots(a, *items, color="ink", r=2.0):
    for p, name, pos in items:
        a.point((float(p[0]), float(p[1])), name, pos=pos, r=r, color=color)


P = (F(2), F(4))
X, Y = (F(1), F(1, 2)), (F(18, 5), F(9, 10))


def between(p, q, k):
    return (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1]))


A, B = between(P, X, F(1, 3)), between(P, Y, F(7, 10))
Z = meet(A, B, X, Y)
G = between(A, B, F(11, 20))
X1 = meet(P, G, X, Y)
assert det(X, Y, Z) == det(A, B, Z) == det(P, G, X1) == det(X, Y, X1) == 0

ALT = ("A plane U with the points X, X', Y and Z on one line, and a point P above it. The point A is on PX and B is on PY. "
       "The line AB meets the line of U in Z. The coloured line from P through the point G of AB ends in X'.")


@figure("g25-vebl-join", size=(FULL * 0.82, 2.9), alt=ALT)
def plot(a):
    a.region([(-0.6, -0.35), (5.6, -0.35), (6.9, 2.0), (0.7, 2.0)], color="muted")
    a.label((5.45, -0.1), "U", pos="left", color="muted")
    through(a, (X, Y, Z), ext=0.45, width=1.0)
    through(a, (P, X), width=1.0)
    through(a, (P, Y), width=1.0)
    through(a, (A, B, Z), ext=0.3, width=1.0)
    through(a, (P, G, X1), color="accent", width=1.6)
    dots(a, (P, "P", "above"), (A, "A", "left"), (B, "B", "above right"), (X, "X", "below"), (Y, "Y", "below"),
         (Z, "Z", "below"))
    dots(a, (G, "G", "above right"), (X1, "X'", "below"), color="accent", r=2.3)

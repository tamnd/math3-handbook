"""G25, Chapter 3, fig:vebl-axiom. The axiom V2, and the form of lem:vebl-triangle."""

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


A, B, E, C = (F(1), F(2)), (F(5), F(0)), (F(15, 4), F(2)), (F(0), F(0))
O, G = meet(A, B, C, E), meet(A, C, B, E)

P, Q, R = (F(9), F(4)), (F(7), F(0)), (F(11), F(0))
Q1 = (F(9) - F(1), F(2))
R1 = (F(9) + F(3, 2), F(1))
M = meet(Q1, R1, Q, R)
assert det(P, Q, Q1) == det(P, R, R1) == det(Q1, R1, M) == 0 and M[0] > R[0]

ALT = ("Left: the lines AB and CE cross in a point, and the coloured lines AC and BE meet in a coloured point. Right: a "
       "triangle PQR and a coloured line that crosses PQ and PR and meets the line QR in a coloured point.")


@figure("g25-vebl-axiom", size=(FULL, 2.3), alt=ALT)
def plot(a):
    through(a, (A, B), ext=0.0, width=1.0)
    through(a, (C, E), ext=0.0, width=1.0)
    through(a, (C, A, G), ext=0.2, color="accent", width=1.3)
    through(a, (B, E, G), ext=0.2, color="accent", width=1.3)
    dots(a, (A, "A", "left"), (B, "B", "right"), (C, "C", "left"), (E, "E", "right"))
    dots(a, (O, None, "above"))
    dots(a, (G, None, "above"), color="accent", r=2.4)
    through(a, (P, Q), ext=0.0, width=1.0)
    through(a, (P, R), ext=0.0, width=1.0)
    through(a, (Q, R, M), ext=0.35, width=1.0)
    through(a, (Q1, R1, M), ext=0.2, color="accent", width=1.3)
    dots(a, (P, "P", "above"), (Q, "Q", "below"), (R, "R", "below"))
    dots(a, (Q1, "Q_1", "above left"), (R1, "R_1", "above right"))
    dots(a, (M, None, "above"), color="accent", r=2.4)

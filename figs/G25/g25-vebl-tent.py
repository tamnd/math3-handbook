"""G25, Chapter 3, fig:vebl-tent. The figure of Desargues as three poles that are cut by two planes.

The picture of a space figure is a figure of Desargues in the plane of the paper. The program computes X, Y, Z with exact
numbers and checks that they are on one line.
"""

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


C = (F(0), F(6))
FEET = ((F(-61, 20), F(2, 25)), (F(-31, 50), F(-27, 50)), (F(11, 5), F(31, 50)))


def on_pole(f, k):
    return (C[0] + k * (f[0] - C[0]), C[1] + k * (f[1] - C[1]))


P, Q, R = (on_pole(f, k) for f, k in zip(FEET, (F(38, 100), F(54, 100), F(57, 100))))
P1, Q1, R1 = (on_pole(f, k) for f, k in zip(FEET, (F(90, 100), F(94, 100), F(85, 100))))
X, Y, Z = meet(P, Q, P1, Q1), meet(P, R, P1, R1), meet(Q, R, Q1, R1)
assert det(X, Y, Z) == 0

ALT = ("Three poles that meet at the top in C. Two triangles PQR and P'Q'R' have one corner on each pole. The lines of "
       "corresponding sides meet in X, Y and Z, and a thick coloured line contains these three points.")


@figure("g25-vebl-tent", size=(FULL * 0.98, 3.5), alt=ALT)
def plot(a):
    pt = [(float(p[0]), float(p[1])) for p in (P, Q, R, P1, Q1, R1)]
    a.region(pt[:3], color="muted")
    a.region(pt[3:], color="muted")
    for f in FEET:
        through(a, (C, f), color="ink", width=1.3)
    for t in ((P, Q, X), (P1, Q1, X), (P, R, Y), (P1, R1, Y), (Q, R, Z), (Q1, R1, Z)):
        through(a, t, color="muted", width=0.7)
    for t in ((P, Q), (Q, R), (P, R), (P1, Q1), (Q1, R1), (P1, R1)):
        through(a, t, width=1.1)
    through(a, (X, Y, Z), ext=0.4, color="accent", width=1.7)
    dots(a, (C, "C", "above"), (P, "P", "left"), (Q, "Q", "below left"), (R, "R", "above right"), (P1, "P'", "left"),
         (Q1, "Q'", "below left"), (R1, "R'", "below right"))
    dots(a, (X, "X", "right"), (Y, "Y", "right"), (Z, "Z", "right"), color="accent", r=2.3)

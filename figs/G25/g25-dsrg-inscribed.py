"""G25, Chapter 2, fig:dsrg-inscribed. The second case of the proof of thm:dsrg-hessenberg.

The triangle P'Q'R' is inscribed in PQR. The program computes the points of eq:dsrg-meets and eq:dsrg-inscribed-points with
exact numbers and checks the lines Q G Y, P H Z and X Y Z.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

P, Q, R = (F(17, 2), F(17, 4)), (F(5, 2), F(15, 4)), (F(7), F(6))
W = (F(-13, 10), F(-1, 2), F(28, 10))
O = tuple(W[0] * P[i] + W[1] * Q[i] + W[2] * R[i] for i in (0, 1))


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(p, q, r, s):
    k, m = line(p, q), line(r, s)
    d = k[0] * m[1] - k[1] * m[0]
    return ((k[1] * m[2] - k[2] * m[1]) / d, (k[2] * m[0] - k[0] * m[2]) / d)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


P1, Q1, R1 = meet(O, P, Q, R), meet(O, Q, P, R), meet(O, R, P, Q)
X, Y, Z = meet(P, Q, P1, Q1), meet(P, R, P1, R1), meet(Q, R, Q1, R1)
G, H = meet(R, X, O, P), meet(R, X, O, Q)
assert det(Q, G, Y) == det(P, H, Z) == det(X, Y, Z) == 0

ALT = ("A triangle PQR and a triangle P'Q'R' whose vertices are on the side lines of PQR, in perspective from O. The line RX "
       "meets OP in G and OQ in H. Three coloured lines contain Q, G, Y, then P, H, Z, and X, Y, Z. The last one is thick.")


@figure("g25-dsrg-inscribed", size=(FULL * 0.95, 3.6), alt=ALT)
def plot(a):
    def through(pts, ext=0.0, **kw):
        pts = sorted((float(p[0]), float(p[1])) for p in pts)
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        u = (ext * (x1 - x0) / n, ext * (y1 - y0) / n)
        a.segment((x0 - u[0], y0 - u[1]), (x1 + u[0], y1 + u[1]), **kw)

    for t in ((O, P, P1, G), (O, Q, Q1, H), (O, R, R1)):
        through(t, color="muted", width=0.7)
    through((R, X, G, H), color="muted", width=0.7, dash="dashed")
    for t in ((P, Q, R1, X), (P, R, Q1, Y), (Q, R, P1, Z), (P1, Q1, X), (P1, R1, Y), (Q1, R1, Z)):
        through(t, width=0.9)
    through((Q, G, Y), color="accent", width=0.9)
    through((P, H, Z), color="accent", width=0.9)
    through((X, Y, Z), ext=0.3, color="accent", width=1.7)
    for p, n, pos in ((O, "O", "left"), (P, "P", "below"), (Q, "Q", "left"), (R, "R", 56), (P1, "P'", "above right"),
                      (Q1, "Q'", "above left"), (R1, "R'", "below"), (G, "G", "above right"), (H, "H", "left")):
        a.point((float(p[0]), float(p[1])), n, pos=pos, r=2.0, gap=6.5 if n == "R" else None)
    for p, n, pos in ((X, "X", "above right"), (Y, "Y", "above"), (Z, "Z", -115)):
        a.point((float(p[0]), float(p[1])), n, pos=pos, r=2.3, color="accent", gap=6.5 if n == "Z" else None)

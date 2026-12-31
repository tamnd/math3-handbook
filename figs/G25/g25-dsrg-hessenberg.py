"""G25, Chapter 2, fig:dsrg-hessenberg. The first case of the proof of thm:dsrg-hessenberg.

The program takes two triangles in perspective from O, computes the points of eq:dsrg-meets and eq:dsrg-hessenberg-points
with exact numbers, and checks the three lines U S1 Z, V S1 Y and X Y Z.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

O, P, Q, R = (F(2), F(11, 4)), (F(3, 4), F(21, 4)), (F(5), F(5, 4)), (F(9), F(5))


def image(p, k):
    return (O[0] + k * (p[0] - O[0]), O[1] + k * (p[1] - O[1]))


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(p, q, r, s):
    k, m = line(p, q), line(r, s)
    d = k[0] * m[1] - k[1] * m[0]
    return ((k[1] * m[2] - k[2] * m[1]) / d, (k[2] * m[0] - k[0] * m[2]) / d)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


P1, Q1, R1 = image(P, F(-1)), image(Q, F(21, 8)), image(R, F(1, 2))
X, Y, Z = meet(P, Q, P1, Q1), meet(P, R, P1, R1), meet(Q, R, Q1, R1)
S, S1 = meet(P, R, Q1, R1), meet(P, Q1, O, R)
U, V = meet(P, Q, O, S), meet(P1, Q1, O, S)
assert det(P, Q1, R1) != 0 and det(Q1, P, R) != 0 and U != V
assert det(U, S1, Z) == det(V, S1, Y) == det(X, Y, Z) == 0

ALT = ("Two triangles PQR and P'Q'R' in perspective from O, with the helping points S, S1, U and V. Three coloured lines "
       "contain U, S1, Z, then V, S1, Y, and X, Y, Z. The last one is thick.")


@figure("g25-dsrg-hessenberg", size=(FULL * 0.95, 3.6), alt=ALT)
def plot(a):
    def through(pts, ext=0.0, **kw):
        pts = sorted((float(p[0]), float(p[1])) for p in pts)
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        u = (ext * (x1 - x0) / n, ext * (y1 - y0) / n)
        a.segment((x0 - u[0], y0 - u[1]), (x1 + u[0], y1 + u[1]), **kw)

    for t in ((O, P, P1), (O, Q, Q1), (O, R, R1, S1)):
        through(t, color="muted", width=0.7)
    through((O, S, U, V), color="muted", width=0.7, dash="dashed")
    through((P, Q1, S1), color="muted", width=0.7, dash="dashed")
    for t in ((P, Q, X, U), (P, R, Y, S), (Q, R, Z), (P1, Q1, X, V), (P1, R1, Y), (Q1, R1, Z, S)):
        through(t, width=0.9)
    through((U, S1, Z), color="accent", width=0.9)
    through((V, S1, Y), color="accent", width=0.9)
    through((X, Y, Z), ext=0.22, color="accent", width=1.7)
    for p, n, pos in ((O, "O", "left"), (P, "P", "below left"), (Q, "Q", "above"), (R, "R", "right"), (P1, "P'", "below"),
                      (Q1, "Q'", 60), (R1, "R'", -18), (S, "S", "below"), (S1, "S_1", "below"),
                      (U, "U", "above"), (V, "V", "above left")):
        a.point((float(p[0]), float(p[1])), n, pos=pos, r=2.0, gap=7.0 if n == "R'" else None)
    for p, n, pos in ((X, "X", "above right"), (Y, "Y", "below right"), (Z, "Z", "right")):
        a.point((float(p[0]), float(p[1])), n, pos=pos, r=2.3, color="accent")

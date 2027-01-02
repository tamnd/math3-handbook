"""G25, Chapter 2, fig:dsrg-baer. A central collineation closes the figure of Desargues.

The axis is the line y = 0 and the centre is C = (35/4, 4). The map sends the point (x, y) to
[x + t y c1 : y + t y c2 : 1 + t y] with t = 3/10. The program checks that each side and its image meet on the axis.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

C, T = (F(35, 4), F(4)), F(3, 10)
P, Q, R = (F(5), F(5, 4)), (F(13, 4), F(5, 2)), (F(4), F(4))


def alpha(p):
    d = 1 + T * p[1]
    return ((p[0] + T * p[1] * C[0]) / d, (p[1] + T * p[1] * C[1]) / d)


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


P1, Q1, R1 = alpha(P), alpha(Q), alpha(R)
X = meet(line(P, Q), line(P1, Q1))
Y = meet(line(P, R), line(P1, R1))
Z = meet(line(Q, R), line(Q1, R1))
assert X[1] == Y[1] == Z[1] == 0 and alpha(C) == C


def f(p, q=None, k=0.0):
    """The point p, or the point beyond q on the line from p."""
    if q is None:
        return (float(p[0]), float(p[1]))
    return (float(p[0]) + (1 + k) * float(q[0] - p[0]), float(p[1]) + (1 + k) * float(q[1] - p[1]))


ALT = ("A horizontal line l with the points Z, Y and X, and a point C at the right above it. Three lines go from C to the "
       "vertices of a triangle PQR and contain the vertices of a second triangle P'Q'R'. The sides PQ and P'Q' meet in X, "
       "the sides PR and P'R' in Y, and the sides QR and Q'R' in Z, all on the line l.")


@figure("g25-dsrg-baer", size=(FULL * 0.8, 2.9), alt=ALT)
def plot(a):
    a.segment((1.2, 0), (7.9, 0), width=1.3)
    a.label((7.9, 0), "l", pos="right")
    for p in (P, Q, R):
        a.segment(f(C), f(C, p, 0.12), color="muted", width=0.8)
    for p, q, m in ((P, Q, X), (P, R, Y), (Q, R, Z)):
        far = max((p, q), key=lambda v: v[1])
        a.segment(f(m), f(m, far), width=0.9)
    for p, q, m in ((P1, Q1, X), (P1, R1, Y), (Q1, R1, Z)):
        far = max((p, q), key=lambda v: v[1])
        a.segment(f(m), f(m, far), color="accent", width=1.0)
    a.point(f(C), "C", pos="right", r=2.0)
    for p, n, pos in ((P, "P", 200), (Q, "Q", "above left"), (R, "R", "above left")):
        a.point(f(p), n, pos=pos, r=2.0)
    for p, n, pos in ((P1, "P'", -15), (Q1, "Q'", 100), (R1, "R'", "above")):
        a.point(f(p), n, pos=pos, r=2.0, color="accent")
    for p, n in ((X, "X"), (Y, "Y"), (Z, "Z")):
        a.point(f(p), n, pos="below", r=2.0)

"""G25, Chapter 6, fig:ndpl-ternary. How T(m, x, b) is read from a plane.

A drawing in the real plane with the line at infinity l = XY drawn as a line. The points b and x lie on OJ, the point
(m) on XY. The program computes (0, b), the point (x, y) on [m, b] and [x], the point y on OJ and the point (1, m).
"""

from mhb.figlib import FULL, figure


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


def on(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < 1e-9


O, X, Y, J = (0.0, 0.0), (10.0, 0.0), (0.0, 6.0), (1.4, 1.05)
U = meet(line(O, J), line(X, Y))
B, XP = (2.4, 1.8), (3.0, 2.25)            # the points b and x of OJ
M = (X[0] + 0.62 * (Y[0] - X[0]), X[1] + 0.62 * (Y[1] - X[1]))   # the point (m) of XY
B0 = meet(line(B, X), line(O, Y))          # (0, b)
P = meet(line(B0, M), line(XP, Y))         # (x, y)
YP = meet(line(P, X), line(O, J))          # the point y of OJ
M1 = meet(line(O, M), line(J, Y))          # (1, m)
assert on(O, J, U) and on(X, Y, U) and on(B0, M, P) and on(XP, Y, P) and on(J, Y, M1)
assert 0 < P[0] < U[0] and 0 < YP[0] < U[0]

ALT = ("A triangle with the vertices O, X and Y. The side XY is the line at infinity and contains the point (m). The line "
       "OJ goes from O to the point U of XY and carries the points b, x and y. The line from (m) to the point (0, b) of "
       "OY meets the line from x to Y in the point (x, y), and the line from (x, y) to X meets OJ in y. The line from O to "
       "(m) meets the line JY in (1, m).")


@figure("g25-ndpl-ternary", size=(FULL * 0.8, 3.2), alt=ALT)
def plot(a):
    a.segment(X, Y, width=1.2)
    a.label((Y[0] + 0.72 * (X[0] - Y[0]) + 0.3, Y[1] + 0.72 * (X[1] - Y[1]) + 0.4), r"l_\infty", pos="center")
    a.segment(O, X, color="muted", width=0.6)
    a.segment(O, Y, color="muted", width=0.6)
    a.segment(O, U, color="muted", width=0.6)
    a.segment(J, Y, color="muted", width=0.5, dash="dashed")
    a.segment(O, M, color="muted", width=0.5, dash="dashed")
    a.segment(B, X, color="muted", width=0.5, dash="dotted")
    a.segment(XP, Y, color="muted", width=0.6)
    a.segment(P, X, color="muted", width=0.5, dash="dotted")
    a.segment(B0, M, color="accent", width=1.2)
    a.point(O, "O", pos="below left", r=2.0)
    a.point(X, "X = (0)", pos="below", r=2.0)
    a.point(Y, r"Y = (\infty)", pos="left", r=2.0)
    a.point(U, "U = (1)", pos="above right", r=2.0)
    a.point(M, "(m)", pos="above right", r=2.0, color="accent")
    a.point(J, "J", pos="below right", r=2.0)
    a.point(B0, "(0, b)", pos="left", r=2.0)
    a.point(P, r=2.2, color="accent")
    a.label((P[0] + 0.5, P[1] + 0.58), "(x, y)", pos="center", color="accent")
    a.point(M1, "(1, m)", pos="left", r=2.0)
    a.point(B, "b", pos="below", r=1.7)
    a.point(XP, "x", pos="below right", r=1.7)
    a.point(YP, "y", pos="above", r=1.7)

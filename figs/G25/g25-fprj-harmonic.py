"""G25, Chapter 4, fig:fprj-harmonic. Two harmonic quadruples on the real line, with the quadrangles that construct them.

For points A, B, C of the axis and a point P off it, a line through C meets PA in R and PB in S, the lines AS and BR meet
in T, and PT meets the axis in the fourth harmonic point D. The program computes D with fractions and checks the cross
ratio (c - a)(d - b) / ((c - b)(d - a)) = -1. Left: a = -1, b = 2 and the line through C = infinity is the parallel
y = 1, so D is the midpoint 1/2. Right: a = 2, b = -2, c = 1, and D is 4.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


AXIS = (F(0), F(1), F(0))


def fourth(a, b, p, through):
    """R, S, T and D for the line `through` (a triple) through the third point."""
    r, s = meet(line(a, p), through), meet(line(b, p), through)
    t = meet(line(a, s), line(b, r))
    return r, s, t, meet(line(p, t), AXIS)


A1, B1, P1 = (F(-1), F(0)), (F(2), F(0)), (F(0), F(5, 2))
R1, S1, T1, D1 = fourth(A1, B1, P1, (F(0), F(1), F(-1)))
assert D1 == (F(1, 2), 0) and D1[0] == (A1[0] + B1[0]) / 2

x = F(2)
A2, B2, C2, P2 = (x, F(0)), (-x, F(0)), (F(1), F(0)), (F(5, 4), F(2))
R2, S2, T2, D2 = fourth(A2, B2, P2, line(C2, (F(2), F(5, 4))))
d = D2[0]
assert d == x * x and (1 - x) * (d + x) / ((1 + x) * (d - x)) == -1


def f(p):
    return (float(p[0]), float(p[1]))


def ext(a, p, q, k=0.25, **kw):
    """The segment through p and q, longer by k at both ends."""
    (x0, y0), (x1, y1) = f(p), f(q)
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    u = (k * (x1 - x0) / n, k * (y1 - y0) / n)
    a.segment((x0 - u[0], y0 - u[1]), (x1 + u[0], y1 + u[1]), **kw)


ALT = ("Two panels, each with a horizontal axis and a quadrangle above it. Left: the points a and b on the axis, a point "
       "P above, a line parallel to the axis that meets PA and PB, two diagonals that meet in T, and the line PT that "
       "meets the axis in the midpoint c. Right: the points minus x, 1, x and x squared on the axis, with the same "
       "construction through the point 1.")


@figure("g25-fprj-harmonic", size=(FULL * 0.95, 2.9), panels=2, alt=ALT)
def plot(a, b):
    a.segment((-1.9, 0.0), (2.9, 0.0), color="ink", width=1.0)
    for p, q in ((A1, P1), (B1, P1), (A1, S1), (B1, R1)):
        a.segment(f(p), f(q), width=0.8, color="muted")
    ext(a, R1, S1, 0.9, width=0.8, color="muted", dash="dashed")
    a.segment(f(P1), f(D1), width=1.2, color="accent")
    a.label((2.75, 1.0), r"\to \infty", pos="above", color="muted")
    a.point(f(P1), "P", pos="above", r=2.0)
    a.point(f(R1), "R", pos="above left", r=2.0)
    a.point(f(S1), "S", pos="above right", r=2.0)
    a.point(f(T1), "T", pos="right", r=2.0, gap=11.5)
    a.point(f(A1), "a", pos="below", r=2.3)
    a.point(f(B1), "b", pos="below", r=2.3)
    a.point(f(D1), "c", pos="below", r=2.5, color="accent")

    b.segment((-2.6, 0.0), (4.6, 0.0), color="ink", width=1.0)
    for p, q in ((A2, P2), (B2, S2), (A2, S2), (B2, R2)):
        b.segment(f(p), f(q), width=0.8, color="muted")
    ext(b, C2, S2, 0.2, width=0.8, color="muted", dash="dashed")
    b.segment(f(P2), f(D2), width=1.2, color="accent")
    b.point(f(P2), "P", pos="above left", r=2.0)
    b.point(f(R2), "R", pos=152, r=2.0, gap=5.5)
    b.point(f(S2), "S", pos="above", r=2.0)
    b.point(f(T2), "T", pos="right", r=2.0)
    b.point(f(B2), "-x", pos="below", r=2.3)
    b.point(f(C2), "1", pos="below", r=2.3)
    b.point(f(A2), "x", pos="below", r=2.3)
    b.point(f(D2), "x^2", pos="below", r=2.5, color="accent")

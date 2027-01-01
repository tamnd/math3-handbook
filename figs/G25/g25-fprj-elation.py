"""G25, Chapter 4, fig:fprj-elation. An elation of the real plane and the construction of the image of a point.

In the affine part x3 = 1 of P^2(R), the axis H is the line y = 0, so phi(x) = x2, and the centre is C = [u] with
u = (c, 0, 1). The elation x -> x + u.t.phi(x) sends (x, y) to ((x + t.c.y) / (1 + t.y), y / (1 + t.y)). The program
checks that it fixes H point by point and that the construction with W = AX . H gives X' = CX . A'W.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

T, CX = F(-1, 4), F(-1)


def el(p):
    return ((p[0] + T * CX * p[1]) / (1 + T * p[1]), p[1] / (1 + T * p[1]))


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


C, A, X = (CX, F(0)), (F(1), F(2)), (F(3), F(1))
H = (F(0), F(1), F(0))
A1 = el(A)
W = meet(line(A, X), H)
X1 = meet(line(C, X), line(A1, W))
assert X1 == el(X) and det(C, A, A1) == 0
assert all(el((F(k, 2), F(0))) == (F(k, 2), 0) for k in range(-6, 12))


def f(p):
    return (float(p[0]), float(p[1]))


def beyond(p, q, k):
    """The point p + k(q - p)."""
    return (float(p[0] + k * (q[0] - p[0])), float(p[1] + k * (q[1] - p[1])))


ALT = ("A horizontal axis H with the centre C on it. A point A goes to A' on the line CA, and a point X goes to X' on "
       "the line CX. The line AX meets H in W, and the line A'W goes through X'.")


@figure("g25-fprj-elation", size=(FULL * 0.8, 2.8), alt=ALT)
def plot(a):
    a.segment((-2.3, 0.0), (5.6, 0.0), color="accent", width=1.4)
    a.label((5.6, 0.0), "H", pos="above left", color="accent")
    a.segment(f(C), beyond(C, A1, 1.12), color="muted", width=0.7)
    a.segment(f(C), beyond(C, X1, 1.12), color="muted", width=0.7)
    a.segment(f(A), beyond(A, W, 1.08), width=0.9)
    a.segment(f(A1), beyond(A1, W, 1.08), width=0.9, dash="dashed")
    a.point(f(C), "C", pos="below", r=2.4, color="accent")
    a.point(f(W), "W", pos="below left", r=2.2, color="accent")
    a.point(f(A), "A", pos="left", r=2.2)
    a.point(f(X), "X", pos="above right", r=2.2)
    a.point(f(A1), "A'", pos="above left", r=2.2)
    a.point(f(X1), "X'", pos="above right", r=2.2)

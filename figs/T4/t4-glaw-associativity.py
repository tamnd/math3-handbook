"""T4, Chapter 2, fig:glaw-associativity.

The two sides of the associative law on y^2 = x^3 - 2x + 2, whose real points form one piece. The points are
P = (9/4, -sqrt(g(9/4))), Q = (-5/4, sqrt(g(-5/4))) and R = (3/2, sqrt(g(3/2))), where
g(x) = x^3 - 2x + 2. Left: the chord through P and Q
gives P * Q, the vertical line gives P + Q, and the chord through P + Q and R gives X = (P + Q) * R, whose reflection is
(P + Q) + R. Right: the chord through Q and R gives Q * R, the vertical line gives Q + R, and the chord through P and
Q + R gives Y = P * (Q + R), whose reflection is P + (Q + R). Both panels end at the same point, drawn larger.

The method: the program computes all points in floating point by the formulas of the chapter, checks that each lies
on the curve and that X and Y agree to 1e-9, and draws the lines through the points they join.
"""

import math

from mhb.figlib import FULL, figure

A, B = -2.0, 2.0


def g(x):
    return x ** 3 + A * x + B


def star(p, q):
    (x1, y1), (x2, y2) = p, q
    lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, y1 + lam * (x3 - x1))


def neg(p):
    return (p[0], -p[1])


P = (2.25, -math.sqrt(g(2.25)))
Q = (-1.25, math.sqrt(g(-1.25)))
R = (1.5, math.sqrt(g(1.5)))
PQs = star(P, Q)
PQ = neg(PQs)
QRs = star(Q, R)
QR = neg(QRs)
X = star(PQ, R)
Y = star(P, QR)
SUM = neg(X)
assert math.dist(X, Y) < 1e-9
for pt in (P, Q, R, PQs, PQ, QRs, QR, X):
    assert abs(pt[1] ** 2 - g(pt[0])) < 1e-9

ROOT = -1.7692923542386314
assert abs(g(ROOT)) < 1e-12


def branch(x1, n=400):
    xs = [ROOT + (x1 - ROOT) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def through(c, *pts, pad=0.35):
    """The segment of the line through the points, a little past the two outermost."""
    pts = sorted(pts)
    pts = [pts[0], pts[-1]]
    d = math.dist(pts[0], pts[1])
    u = ((pts[1][0] - pts[0][0]) / d, (pts[1][1] - pts[0][1]) / d)
    a = (pts[0][0] - pad * u[0], pts[0][1] - pad * u[1])
    b = (pts[1][0] + pad * u[0], pts[1][1] + pad * u[1])
    c.line(a, b, color="ink", width=0.6)


ALT = ("Two panels with the same curve, one piece that opens to the right. In each panel two chords and two dashed "
       "vertical segments lead from three points P, Q and R to a final point, drawn larger. On the left the chords "
       "pass through P and Q, and then through P + Q and R. On the right they pass through Q and R, and then through "
       "P and Q + R. The final point is at the same place in both panels.")


@figure("t4-glaw-associativity", size=(FULL, 2.9), panels=2, alt=ALT)
def assoc(a, b):
    for c in (a, b):
        c.view(-2.1, 2.8, -3.5, 3.5)
        c.segment((-2.0, 0), (2.5, 0), color="muted", width=0.4)
        c.curve(branch(2.4))
        c.point(P, "P", pos="above right")
        c.point(Q, "Q", pos="above")
        c.point(R, "R", pos="below right")
        c.helper(X, SUM)
    through(a, P, Q, PQs)
    a.helper(PQs, PQ)
    through(a, PQ, R, X)
    a.point(PQs, "P * Q", pos="above right")
    a.point(PQ, "P + Q", pos="below right")
    a.point(X, "X", pos="left")
    a.point(SUM, r=2.8)
    a.label(SUM, "(P + Q) + R", pos="above left", gap=4)
    a.caption = "First P + Q"
    through(b, Q, R, QRs)
    b.helper(QRs, QR)
    through(b, P, QR, Y)
    b.point(QRs, "Q * R", pos="below left")
    b.point(QR)
    b.label(QR, "Q + R", pos="right", gap=10)
    b.point(Y, "Y", pos="below left")
    b.point(SUM, r=2.8)
    b.label(SUM, "P + (Q + R)", pos="above left", gap=4)
    b.caption = "First Q + R"

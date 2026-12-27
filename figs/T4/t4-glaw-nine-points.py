"""T4, Chapter 2, fig:glaw-nine-points.

The nine points of the Cayley-Bacharach argument for the triple P, Q, R of fig:glaw-associativity on
y^2 = x^3 - 2x + 2. The solid lines are l1 through P, Q, P * Q; l2 through P + Q, R, X; and l3, the vertical line
through Q * R, O, Q + R. The dashed lines are m1 through Q, R, Q * R; m2, the vertical line through P * Q, O, P + Q;
and m3 through P, Q + R and X. The point O is at infinity, where the two vertical lines meet.

The method: the program computes the points as in fig:glaw-associativity, and checks that each line holds its three
points: for the lines through O, that the two finite points have the same x.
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


def collinear(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < 1e-9


P = (2.25, -math.sqrt(g(2.25)))
Q = (-1.25, math.sqrt(g(-1.25)))
R = (1.5, math.sqrt(g(1.5)))
PQs = star(P, Q)
PQ = neg(PQs)
QRs = star(Q, R)
QR = neg(QRs)
X = star(PQ, R)
assert math.dist(X, star(P, QR)) < 1e-9
assert collinear(P, Q, PQs) and collinear(PQ, R, X) and collinear(Q, R, QRs) and collinear(P, QR, X)
assert abs(PQs[0] - PQ[0]) < 1e-12 and abs(QRs[0] - QR[0]) < 1e-12

ROOT = -1.7692923542386314


def branch(x1, n=400):
    xs = [ROOT + (x1 - ROOT) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def at(p, q, x):
    """The point of the line through p and q with the abscissa x."""
    return (x, p[1] + (q[1] - p[1]) / (q[0] - p[0]) * (x - p[0]))


def through(c, *pts, dash="solid", pad=0.35):
    pts = sorted(pts)
    pts = [pts[0], pts[-1]]
    d = math.dist(pts[0], pts[1])
    u = ((pts[1][0] - pts[0][0]) / d, (pts[1][1] - pts[0][1]) / d)
    a = (pts[0][0] - pad * u[0], pts[0][1] - pad * u[1])
    b = (pts[1][0] + pad * u[0], pts[1][1] + pad * u[1])
    c.line(a, b, color="ink" if dash == "solid" else "series1", width=0.7, dash=dash)
    return a, b


ALT = ("A curve in one piece that opens to the right, with eight marked points: P, Q, R, P * Q, P + Q, Q * R, Q + R "
       "and X. The ninth point O lies at infinity. Three solid lines and three dashed lines pass through them. Two "
       "of the lines are vertical, one solid and one dashed, and they meet at O.")


@figure("t4-glaw-nine-points", size=(FULL * 0.8, 3.2), alt=ALT)
def nine(c):
    c.view(-2.2, 2.8, -3.5, 3.5)
    c.curve(branch(2.4), color="muted", width=0.8)
    l1 = through(c, P, Q, PQs)
    l2 = through(c, PQ, R, X)
    c.segment((QR[0], -3.3), (QR[0], 3.1), color="ink", width=0.7)
    m1 = through(c, Q, R, QRs, dash="dashed")
    c.segment((PQ[0], -3.3), (PQ[0], 3.1), color="series1", width=0.7, dash="dashed")
    m3 = through(c, P, QR, X, dash="dashed")
    c.point(P, "P", pos="above right")
    c.point(Q)
    c.label((Q[0] + 0.42, Q[1] - 0.2), "Q", pos="center")
    c.point(R, "R", pos="below right")
    c.point(PQs, "P * Q", pos="above right")
    c.point(PQ, "P + Q", pos="below right")
    c.point(QRs, "Q * R", pos="above right")
    c.point(QR)
    c.label((QR[0] + 0.42, QR[1] - 0.6), "Q + R", pos="center")
    c.point(X)
    c.label(X, "X", pos="left", gap=5.5)
    c.label((PQ[0], 3.1), r"m_2", pos="above")
    c.label((QR[0], 3.1), r"\ell_3", pos="above")
    c.label(at(P, Q, -1.85), r"\ell_1", pos="right")
    c.label(at(R, X, 2.45), r"\ell_2", pos="below right")
    c.label(at(Q, R, 2.55), r"m_1", pos="below")
    c.label(at(P, X, -1.95), r"m_3", pos="above")

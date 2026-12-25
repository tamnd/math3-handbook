"""N5, Chapter 13, fig:ell-addition.

The chord construction on the cubic y^2 = 4x^3 - 4x + 4, whose real points form one piece. P and Q are the points of
the curve with x = -1 and x = 1.2 and y > 0. The line through them meets the curve in a third point R, and
the reflection of R in the x-axis is P + Q. The x-coordinate of R is m^2/4 - xP - xQ, where m is the slope.

The method: the program checks that P, Q and R lie on the curve and on the line, and that the cubic
4x^3 - 4x + 4 - (m x + b)^2 has the three roots xP, xQ, xR.
"""

import math

from mhb.figlib import FULL, figure


def p(x):
    return 4 * x ** 3 - 4 * x + 4


XP, XQ = -1.0, 1.2
P = (XP, math.sqrt(p(XP)))
Q = (XQ, math.sqrt(p(XQ)))
M = (Q[1] - P[1]) / (Q[0] - P[0])
B = P[1] - M * P[0]
XR = M * M / 4 - XP - XQ
R = (XR, M * XR + B)
S = (XR, -R[1])
for pt in (P, Q, R, S):
    assert abs(pt[1] ** 2 - p(pt[0])) < 1e-9
for x in (XP, XQ, XR):
    assert abs(p(x) - (M * x + B) ** 2) < 1e-9
ROOT = -1.3247179572
assert abs(p(ROOT)) < 1e-8


def branch(x0, x1, n=400):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(p(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("A curve that opens to the right, crossing the x-axis once on the left. Two points P and Q on its upper half "
       "lie on a straight line, which meets the curve again at a third point R between them, also on the upper half. "
       "A dashed vertical segment joins R to its mirror image in the x-axis, labelled P + Q.")


@figure("n5-ell-addition", size=(FULL * 0.6, 2.8), alt=ALT)
def addition(c):
    c.view(-2.0, 2.4, -3.6, 3.6)
    c.axes(-1.8, 2.0, -3.3, 3.3, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[], over=0.2, zero="")
    c.curve(branch(ROOT, 1.75))
    c.line(P, Q, color="ink", width=0.6)
    c.helper(R, S)
    c.point(P, "P", pos="above left")
    c.point(Q, "Q", pos="above left")
    c.point(R, "R", pos="below left")
    c.point(S)
    c.label(S, "P + Q", pos="right", gap=5.5)  # clear of the y axis

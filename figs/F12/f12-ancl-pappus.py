"""F12, Chapter 8, fig:ancl-pappus. The problem of Pappus for four lines, in modern coordinates. The lines are
l1: y = 0, l2: x = 0, l3: x + y = 4 and l4: 2x + y + 2 = 0. With the signed distances d1 = y, d2 = x,
d3 = (4 - x - y)/sqrt 2 and d4 = (2x + y + 2)/sqrt 5, the points with d1 d2 = -sqrt(10) d3 d4 fill the ellipse
2x^2 + 2xy + y^2 - 6x - 2y - 8 = 0. It passes through the four points where l1 or l2 meets l3 or l4. One point P
of the ellipse is drawn with its perpendiculars to the four lines. The program checks the equation, the four
points, that the curve is an ellipse, and that the product of the distances of P to l1 and l2 is sqrt 10 times the
product of its distances to l3 and l4."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# Each line as (a, b, c) with a x + b y + c = 0.
LINES = [(0.0, 1.0, 0.0), (1.0, 0.0, 0.0), (1.0, 1.0, -4.0), (2.0, 1.0, 2.0)]


def dist(line, p):
    a, b, c = line
    return abs(a * p[0] + b * p[1] + c) / math.hypot(a, b)


def foot(line, p):
    a, b, c = line
    t = (a * p[0] + b * p[1] + c) / (a * a + b * b)
    return (p[0] - a * t, p[1] - b * t)


def F(x, y):
    return 2 * x * x + 2 * x * y + y * y - 6 * x - 2 * y - 8


# The ellipse is the set d1 d2 = -sqrt(10) d3 d4 with signed distances: x y = -(4 - x - y)(2x + y + 2).
for x, y in ((0.3, -1.7), (2.0, 5.0), (-3.0, 1.0)):
    assert math.isclose(x * y + (4 - x - y) * (2 * x + y + 2), -F(x, y), abs_tol=1e-12)
CORNERS = [(4.0, 0.0), (-1.0, 0.0), (0.0, 4.0), (0.0, -2.0)]
for p in CORNERS:
    assert abs(F(*p)) < 1e-12
assert 2 * 2 - 4 * 2 * 1 < 0  # B^2 - 4AC < 0: an ellipse
CEN = (2.0, -1.0)
assert F(*CEN) < 0


def ray(theta):
    """The point of the ellipse on the ray from the centre at the angle theta: F(CEN + t u) = 0 with t > 0."""
    u = (math.cos(theta), math.sin(theta))
    a = 2 * u[0] ** 2 + 2 * u[0] * u[1] + u[1] ** 2
    b = 4 * CEN[0] * u[0] + 2 * (CEN[0] * u[1] + CEN[1] * u[0]) + 2 * CEN[1] * u[1] - 6 * u[0] - 2 * u[1]
    c = F(*CEN)
    t = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return (CEN[0] + t * u[0], CEN[1] + t * u[1])


ELL = [ray(t) for t in np.linspace(0, 2 * math.pi, 241)]
for p in ELL:
    assert abs(F(*p)) < 1e-9
X0, X1, Y0, Y1 = -3.2, 6.6, -6.8, 5.6
assert all(X0 < x < X1 and Y0 < y < Y1 for x, y in ELL)

P = ray(math.radians(-40.0))
d = [dist(l, P) for l in LINES]
assert math.isclose(d[0] * d[1], math.sqrt(10) * d[2] * d[3])
FEET = [foot(l, P) for l in LINES]
for l, q in zip(LINES, FEET):
    assert abs(l[0] * q[0] + l[1] * q[1] + l[2]) < 1e-12

NAMES = ["\\ell_1", "\\ell_2", "\\ell_3", "\\ell_4"]
# A place for the name of each line, near one end of it, and the side of the line to put it on.
TAGS = [((6.2, 0.0), "above"), ((0.0, 5.2), "right"), ((-1.0, 5.0), "right"), ((-3.0, 4.0), "right")]
for l, (q, _) in zip(LINES, TAGS):
    assert abs(l[0] * q[0] + l[1] * q[1] + l[2]) < 1e-12

ALT = ("Four straight lines: a horizontal line, a vertical line, a line falling from the upper left to the lower "
       "right, and a steeper line falling from the upper left to the lower right. They are labeled l1 to l4. An "
       "ellipse, tilted, passes through the four points where l1 or l2 meets l3 or l4. A point P on the lower right "
       "part of the ellipse has four dashed perpendiculars, one to each line.")


@figure("f12-ancl-pappus", size=(3.0, 3.6), aspect="equal", alt=ALT)
def draw(c):
    c.view(X0, X1, Y0, Y1)
    for l in LINES:
        a, b, cc = l
        p0 = (-a * cc / (a * a + b * b), -b * cc / (a * a + b * b))
        c.line(p0, (p0[0] - b, p0[1] + a), color="ink", width=style.VECTOR)
    c.curve(ELL, color="series1", width=style.CURVE)
    for q in FEET:
        c.segment(P, q, color="muted", width=style.CTRL, dash="dashed")
    for q in CORNERS:
        c.point(q, r=1.3)
    c.point(P, "P", pos="below right")
    for name, (q, pos) in zip(NAMES, TAGS):
        c.label(q, name, pos=pos, size="footnotesize")

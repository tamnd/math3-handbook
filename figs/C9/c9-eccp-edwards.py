"""C9, Chapter 7, fig:eccp-edwards. The real Edwards curve x^2 + y^2 = 1 - 30 x^2 y^2 and one Edwards sum.

The curve is drawn in polar form: on the ray of angle t the radius r solves d c^2 s^2 r^4 - r^2 + 1 = 0 with
c = cos t and s = sin t. The program takes P1 and P2 on the curve, computes their Edwards sum, and asserts that
all three points lie on the curve to 1e-12. The dashed circle is the case d = 0.
"""

import math

from mhb.figlib import figure

D = -30.0


def radius(t):
    q = (math.cos(t) * math.sin(t)) ** 2
    if q < 1e-15:
        return 1.0
    return math.sqrt((math.sqrt(1 - 4 * D * q) - 1) / (-2 * D * q))


def on_curve(x, y):
    return abs(x * x + y * y - 1 - D * x * x * y * y) < 1e-12


def point_at(x, sign=1.0):
    return (x, sign * math.sqrt((1 - x * x) / (1 - D * x * x)))


def add(p, q):
    e = D * p[0] * q[0] * p[1] * q[1]
    return ((p[0] * q[1] + p[1] * q[0]) / (1 + e), (p[1] * q[1] - p[0] * q[0]) / (1 - e))


CURVE = [(radius(t) * math.cos(t), radius(t) * math.sin(t))
         for t in (2 * math.pi * k / 720 for k in range(721))]
assert all(on_curve(x, y) for x, y in CURVE)
P1 = point_at(0.62)
P2 = point_at(-0.2)
S = add(P1, P2)
assert on_curve(*P1) and on_curve(*P2) and on_curve(*S)
assert add(P1, (0.0, 1.0)) == P1

ALT = ("A closed curve shaped like a rounded star with four points, through (1, 0), (0, 1), (-1, 0) and (0, -1), "
       "drawn inside a dashed unit circle that touches it at these four points. Two points P1 and P2 lie on the "
       "upper part and their sum P1 + P2 is a third point of the curve; the neutral element (0, 1) is marked.")


@figure("c9-eccp-edwards", size=(3.2, 3.2), alt=ALT)
def edwards(c):
    c.axes(-1.25, 1.25, -1.25, 1.25, xticks=(-1, 1), yticks=(-1, 1))
    c.circle((0, 0), 1.0, color="muted", dash="dashed")
    c.curve(CURVE, color="accent")
    c.point(P1, "P_1", pos="above right")
    c.point(P2, "P_2", pos="above left")
    c.point(S, "P_1 + P_2", pos="right")
    c.point((0.0, 1.0), "(0, 1)", pos="above right", color="muted")

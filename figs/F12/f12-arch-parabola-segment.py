"""F12, Chapter 4, fig:arch-parabola-segment. The geometric quadrature of the parabola (Heath 1897, pp. 249-252,
Quadrature of the Parabola, Propositions 23 and 24): in the segment of y = x^2 cut off by the chord from Q = (-1, 1)
to q = (1, 1), the triangle QPq with P = (0, 0) has area 1. The two triangles in the remaining pieces have
together a quarter of that area. The program checks the areas."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def f(x):
    return x * x


def area(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])) / 2


Q, P, q = (-1.0, 1.0), (0.0, 0.0), (1.0, 1.0)
R1, R2 = (-0.5, f(-0.5)), (0.5, f(0.5))
T = area(Q, P, q)
assert abs(T - 1.0) < 1e-12 and abs(T - 2 ** 3 / 8) < 1e-12
assert abs(area(Q, R1, P) + area(P, R2, q) - T / 4) < 1e-12
segment = 2 * 1 - 2 / 3  # area between y = 1 and y = x^2 on [-1, 1]
assert abs(segment - 4 * T / 3) < 1e-12
xs = [-1.04 + 2.08 * k / 120 for k in range(121)]
curve = [(x, f(x)) for x in xs]

ALT = ("The parabola y = x squared and the chord from Q at (-1, 1) to q at (1, 1). The large triangle QPq, with P at "
       "the vertex, is tinted. The two pieces of the segment left over each hold a smaller triangle, with third "
       "vertices at x = -1/2 and x = 1/2, tinted in a second color.")


@figure("f12-arch-parabola-segment", size=(2.6, 1.6), aspect="equal", alt=ALT)
def draw(cv):
    cv.region([Q, P, q], color="series1")
    cv.region([Q, R1, P], color="series2")
    cv.region([P, R2, q], color="series2")
    cv.curve(curve, color="ink", width=style.CURVE)
    cv.segment(Q, q, color="ink", width=style.VECTOR)
    cv.polygon([Q, P, q], color="ink", width=style.CTRL)
    cv.polygon([Q, R1, P], color="ink", width=style.CTRL)
    cv.polygon([P, R2, q], color="ink", width=style.CTRL)
    cv.point(Q, "Q", pos="left")
    cv.point(q, "q", pos="right")
    cv.point(P, "P", pos="below")
    cv.point(R1, "R", pos="left")
    cv.point(R2, "r", pos="right")

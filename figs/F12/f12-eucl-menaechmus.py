"""F12, Chapter 3, fig:eucl-menaechmus. The two parabolas of Menaechmus as Eutocius reports them (Heath 1921,
vol. I, pp. 251-255), with a = 1 and b = 2: x^2 = ay and y^2 = bx meet at the origin and at the point with
x^3 = a^2 b = 2, the side of the cube with twice the volume of the unit cube. The program finds the meeting point
by bisection and checks it."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

a, b = 1.0, 2.0
lo, hi = 0.5, 2.0  # x^4/a^2 - b x changes sign on [lo, hi]
f = lambda x: x ** 4 / a ** 2 - b * x  # noqa: E731
assert f(lo) < 0 < f(hi)
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
X = (lo + hi) / 2
Y = X * X / a
assert abs(X ** 3 - a * a * b) < 1e-12 and abs(Y * Y - b * X) < 1e-12
assert abs(X - 2 ** (1 / 3)) < 1e-12 and abs(Y ** 3 - a * b * b) < 1e-12
XMAX, YMAX = 2.0, 2.2

ALT = ("Axes x and y. The parabola x squared equals y opens upward, and the parabola y squared equals 2x opens "
       "to the right. Both pass through the origin. They meet again at a point P near (1.26, 1.59); dashed "
       "lines from P meet the x axis at the cube root of 2 and the y axis at the cube root of 4.")


@figure("f12-eucl-menaechmus", size=(2.8, 2.6), aspect="equal", alt=ALT)
def draw(cv):
    cv.axes(0, XMAX, 0, YMAX, xticks=[1, 2], yticks=[1, 2])
    cv.function(lambda x: x * x / a, 0, math.sqrt(a * YMAX), color="series1")
    cv.curve([(y * y / b, y) for y in [YMAX * k / 200 for k in range(201)] if y * y / b <= XMAX],
             color="series2")
    cv.segment((X, 0), (X, Y), color="muted", width=style.CTRL, dash="dashed")
    cv.segment((0, Y), (X, Y), color="muted", width=style.CTRL, dash="dashed")
    cv.point((X, Y), "P", pos="above left")
    cv.label((X, 0), r"\sqrt[3]{2}", pos="below right", size="footnotesize")
    cv.label((0, Y), r"\sqrt[3]{4}", pos="left", size="footnotesize")
    cv.label((1.45, 1.45 ** 2), "x^2 = y", pos="left", color="series1", size="footnotesize")
    cv.label((1.9, math.sqrt(2 * 1.9)), "y^2 = 2x", pos="below right", color="series2", size="footnotesize")

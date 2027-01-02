"""F12, Chapter 8, fig:ancl-fermat-steps. Fermat's quadrature of y = x^n (Varia opera 1679, pp. 44-48) for n = 2,
a = 1 and the ratio r = 0.7. The points a, ar, ar^2, ... fall toward 0 in a geometric progression, and over each
piece [ar^(j+1), ar^j] stands a rectangle with the height (ar^j)^2 of the curve at its right end. The widths and
the heights fall in geometric progressions, so the rectangles add up to a^3 (1 - r)/(1 - r^3) = 0.45662... for all
of them; as r tends to 1 the sum tends to a^3/3. The program checks this sum against a long partial sum."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

A, R, N, SHOW = 1.0, 0.7, 2, 9


def f(x):
    return x ** N


total = sum((A * R ** j - A * R ** (j + 1)) * f(A * R ** j) for j in range(400))
closed = A ** (N + 1) * (1 - R) / (1 - R ** (N + 1))
assert math.isclose(total, closed) and math.isclose(closed, 0.3 / 0.657)
assert closed > A ** 3 / 3  # the rectangles lie above the curve
RECTS = []
for j in range(SHOW):
    x1, x0 = A * R ** j, A * R ** (j + 1)
    RECTS.append([(x0, 0.0), (x1, 0.0), (x1, f(x1)), (x0, f(x1))])
# The last rectangle drawn is narrow: its width is 0.7^8 * 0.3, about 0.017.
assert 0.01 < A * R ** (SHOW - 1) * (1 - R) < 0.02

ALT = ("The graph of y = x squared from 0 to 1, rising from the origin. Under it and a little above it stand nine "
       "rectangles, each as wide as a piece between two points of the geometric progression 1, 0.7, 0.49, and so on, "
       "and as tall as the curve at the right end of the piece. The rectangles get narrower and lower toward 0. The "
       "points 1, 0.7 and 0.49 on the x axis are marked a, ar and ar squared.")


@figure("f12-ancl-fermat-steps", size=(3.2, 2.6), aspect="auto", alt=ALT)
def draw(c):
    for rect in RECTS:
        c.region(rect, color="series2", k=0.75, edge="series2", width=style.CONSTR)
    c.axes(0.0, 1.1, 0.0, 1.1, xlabel="x", ylabel="y", xticks=[A * R * R, A * R, A], yticks=[],
           xticklabels=["ar^2", "ar", "a"], zero="0")
    c.function(f, 0.0, 1.05, color="series1", width=style.CURVE)
    c.label((0.3, 0.6), "y = x^2", pos="center", size="footnotesize", color="series1")

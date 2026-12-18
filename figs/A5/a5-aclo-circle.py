"""A5, Chapter 11, fig:aclo-circle. The rational parametrization of the circle.

The line through (-1, 0) with slope t meets x^2 + y^2 = 1 again at ((1 - t^2)/(1 + t^2), 2t/(1 + t^2)). For t = 1/2,
2/3, 3/4 this gives (3/5, 4/5), (5/13, 12/13), (7/25, 24/25). The program checks the points with exact fractions:
on the circle, on the line, and equal to the claimed values, and that t = q/p gives the triple
(p^2 - q^2, 2pq, p^2 + q^2).
"""

from fractions import Fraction as F

from mhb.figlib import figure, tint

SLOPES = [F(1, 2), F(2, 3), F(3, 4)]
POINTS = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in SLOPES]
assert POINTS == [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(7, 25), F(24, 25))]
for t, (x, y) in zip(SLOPES, POINTS):
    assert x * x + y * y == 1 and y == t * (x + 1)
    p, q = t.denominator, t.numerator
    a, b, c = p * p - q * q, 2 * p * q, p * p + q * q
    assert a * a + b * b == c * c and F(a, c) == x and F(b, c) == y

ALT = ("The unit circle with the point minus 1, 0 marked. Three lines leave this point with slopes one half, two "
       "thirds and three quarters, and meet the circle again at the points 3/5, 4/5, then 5/13, 12/13, then 7/25, "
       "24/25, which are marked. A list at the right gives each slope with its point.")

COLS = ["accent", "ink", tint("accent", 0.55)]
NAMES = [r"(\tfrac35, \tfrac45)", r"(\tfrac{5}{13}, \tfrac{12}{13})", r"(\tfrac{7}{25}, \tfrac{24}{25})"]


@figure("a5-aclo-circle", size=(4.2, 2.8), alt=ALT)
def circle(c):
    c.axes(-1.3, 1.3, -1.2, 1.2, xticks=[], yticks=[], zero="", over=0.2)
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    for k, (t, (x, y), col, name) in enumerate(zip(SLOPES, POINTS, COLS, NAMES)):
        x, y = float(x), float(y)
        c.segment((-1, 0), (x + 0.12, float(t) * (x + 1.12)), color=col, width=0.7)
        c.point((x, y), color=col)
        c.label((1.45, 1.05 - 0.42 * k), rf"t = \tfrac{{{t.numerator}}}{{{t.denominator}}}:\ " + name, pos="right",
                size="footnotesize", color=col)
    c.point((-1, 0), r"(-1, 0)", pos="below left", color="ink", size="footnotesize")
    c.view(-1.6, 3.1, -1.3, 1.5)

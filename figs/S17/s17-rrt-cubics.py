"""S17, Chapter 9, fig:rrt-cubics (05-rrt-cubics.md).

(a) t^3 + 6t - 20 = (t - 2)(t^2 + 2t + 10): one real root 2, and D = 10^2 + 2^3 = 108 > 0.
(b) x^3 - 15x - 4 = (x - 4)(x^2 + 4x + 1): three real roots 4, -2 +- sqrt(3), and D = 2^2 - 5^3 = -121 < 0.
"""
from math import sqrt

from mhb.figlib import FULL, figure

f = lambda t: t**3 + 6 * t - 20
g = lambda x: x**3 - 15 * x - 4
for t in range(-5, 6):
    assert f(t) == (t - 2) * (t * t + 2 * t + 10)
    assert g(t) == (t - 4) * (t * t + 4 * t + 1)
assert (-20 / 2) ** 2 + (6 / 3) ** 3 == 108 and (-4 / 2) ** 2 + (-15 / 3) ** 3 == -121
R = [4, -2 + sqrt(3), -2 - sqrt(3)]
assert all(abs(g(r)) < 1e-9 for r in R)


@figure("s17-rrt-cubics", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt="Two panels. On the left, the graph of t cubed plus 6t minus 20 rises from left to right and crosses the axis once, at 2. On the right, the graph of x cubed minus 15x minus 4 crosses the axis three times: near minus 3.73, near minus 0.27, and at 4.")
def cubics(a, b):
    a.axes(-1.3, 3.3, -30, 28, xlabel="t", xticks=[-1, 1, 2, 3], yticks=[-20, -10, 10, 20], grid=True)
    a.function(f, -1.1, 3.0, color="series1", ymax=28)
    a.point((2, 0), color="ink", r=2.2)
    b.axes(-4.6, 4.9, -30, 36, xticks=[-4, -2, 2, 4], yticks=[-20, 20], grid=True)
    b.function(g, -4.45, 4.75, color="series1", ymax=36)
    for r in R:
        b.point((r, 0), color="ink", r=2.2)
    a.caption = "$t^3 + 6t - 20$"
    b.caption = "$x^3 - 15x - 4$"

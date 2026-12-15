"""S15, Chapter 8, fig:qf-opening (index.md).

The graph of y = 2x^2 + 3x - 1 between the heights -2.2 and 8, with its two roots (-3 +- sqrt 17)/4, near 0.28 and
-1.78, marked on the x-axis.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

f = lambda x: 2 * x * x + 3 * x - 1
r1, r2 = (-3 - sqrt(17)) / 4, (-3 + sqrt(17)) / 4
assert abs(f(r1)) < 1e-12 and abs(f(r2)) < 1e-12


@figure("s15-qf-opening", size=(WIDE, 2.3), aspect="auto", alt="A cup-shaped graph of y = 2x squared + 3x - 1. Its lowest point lies below the x-axis, near x = -0.75. The graph crosses the x-axis at two marked points, near -1.78 and near 0.28.")
def opening(c):
    c.axes(-3.3, 1.8, -2.5, 8.5, xticks=[-3, -2, -1, 1], yticks=[-2, 2, 4, 6, 8], grid=True)
    c.function(f, -3.12, 1.62, color="ink")
    c.point((r1, 0), color="accent")
    c.label((-2.6, 1.4), r"\frac{-3 - \sqrt{17}}{4}", pos="center", size="footnotesize", color="accent")
    c.point((r2, 0), color="accent")
    c.label((1.0, 1.0), r"\frac{-3 + \sqrt{17}}{4}", pos="center", size="footnotesize", color="accent")
    c.label((-2.4, 7.0), "y = 2x^2 + 3x - 1", pos="right", size="footnotesize")

"""G7, Chapter 3, fig:mrat-elimination. A parabola and a hyperbola over the y-line, and their images.

The program checks that y = x^2 - 1 has a complex solution x for each y, that xy = 1 has none for y = 0, and that the point
over y goes to infinity when y goes to 0.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure, style

for y in (-3, -1.5, -1, 0, 2):
    x = cmath.sqrt(y + 1)
    assert abs(x * x - 1 - y) < 1e-12
assert all(abs(1 / y) >= n for n, y in ((10, 0.1), (100, -0.01)))

ALT = ("Two panels. Left: a parabola that opens upward, and to its right a vertical line, its image, which is thick "
       "everywhere. Horizontal arrows go from the parabola to the line. Right: the two branches of a hyperbola, and to the "
       "right a vertical line that is thick except at the hollow point 0. The ends of the branches near the height 0 "
       "carry arrows, one to the right and one to the left, with the sign for infinity.")
XL = 4.4


@figure("g7-mrat-elimination", size=(FULL, 2.5), panels=2, alt=ALT)
def elimination(a, b):
    for cv in (a, b):
        cv.segment((-3.0, 0), (3.2, 0), color="light", width=0.5)
        cv.segment((0, -2.4), (0, 2.6), color="light", width=0.5)
        cv.segment((XL, -2.4), (XL, 2.6), color="accent", width=style.CURVE)
        cv.label((XL, 2.6), r"\mathbb{A}^1", pos="above", size="footnotesize")
        cv.label((XL, 0), "0", pos="right", size="footnotesize", gap=4)
    a.function(lambda x: x * x - 1, -1.88, 1.88, color="accent")
    a.label((-1.8, 2.3), r"y = x^2 - 1", pos="left", size="footnotesize", gap=4)
    for y in (0.0, 1.2):
        x = float(np.sqrt(y + 1))
        a.point((x, y), color="ink")
        a.arrow((x + 0.15, y), (XL - 0.15, y), color="ink", width=0.6)
        a.point((XL, y), color="ink")
    for s in (1, -1):
        xs = np.geomspace(0.4, 2.7, 90)
        b.curve([(s * x, s / x) for x in xs], color="accent")
        b.arrow((s * 2.7, s / 2.7), (s * 3.3, s / 3.3), color="accent", width=style.CURVE)
        b.label((s * 3.05, s * 0.33), r"\infty", pos="above" if s > 0 else "below", size="footnotesize", gap=4)
        y = s * 1.5
        b.point((1 / y, y), color="ink")
        b.arrow((1 / y + 0.15, y), (XL - 0.15, y), color="ink", width=0.6)
        b.point((XL, y), color="ink")
    b.label((-0.5, 2.0), r"xy = 1", pos="left", size="footnotesize", gap=4)
    b.point((XL, 0), color="ink", hollow=True, r=2.4)

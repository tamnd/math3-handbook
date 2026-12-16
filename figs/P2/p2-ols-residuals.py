"""P2, Chapter 10, fig:ols-residuals (01-ols-line.md). The residuals of the five points of the spring as squares.

The data are those of ex:ols-spring: x = 1, ..., 5 and y = 2, 3, 5, 4, 6. The least squares line is 1.3 + 0.9 x with
the residuals -0.2, -0.1, 1.0, -0.9, 0.2 and RSS = 1.9. Panel (a) draws each residual as a vertical segment with a
square on it, to the left of a point above the line and to the right of a point below it. Panel (b) draws the line 1 + x, which goes through three of the points, and its squares, whose residuals
0, 0, 1, -1, 0 give the sum of squares 2 > 1.9.
"""

import numpy as np
from olskit import fit, line_design

from mhb.figlib import FULL, figure, style

X = np.arange(1.0, 6.0)
Y = np.array([2.0, 3.0, 5.0, 4.0, 6.0])
B, E, _, _, _ = fit(line_design(X), Y)
assert np.allclose(B, [1.3, 0.9]) and np.allclose(E, [-0.2, -0.1, 1.0, -0.9, 0.2])
assert abs(E @ E - 1.9) < 1e-12
E2 = Y - (1 + X)
assert np.allclose(E2, [0, 0, 1, -1, 0]) and E2 @ E2 == 2.0

ALT = ("Two panels with the same five points. (a) The line 1.3 + 0.9 x, with a vertical segment from each point to "
       "the line and a square drawn on each segment; the areas add up to 1.9. (b) The line 1 + x, which passes "
       "through three points, with two unit squares; the areas add up to 2.")


@figure("p2-ols-residuals", size=(FULL, 2.2), panels=2, share=True, aspect="equal", alt=ALT)
def residuals(a, b):
    for p, b0, b1, total in ((a, B[0], B[1], "1.9"), (b, 1.0, 1.0, "2")):
        p.axes(0, 6.3, 0, 7.3, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5], yticks=[2, 4, 6], over=0.3)
        p.segment((0.3, b0 + b1 * 0.3), (6.0, b0 + b1 * 6.0), color="accent", width=style.CURVE)
        for x, y in zip(X, Y):
            f = b0 + b1 * x
            e = y - f
            if abs(e) > 1e-12:
                side = abs(e)
                lo, hi = min(y, f), max(y, f)
                x1 = x - side if e > 0 else x + side  # a point above the line gets its square on the left
                p.region([(x, lo), (x1, lo), (x1, hi), (x, hi)], color="accent", edge="accent", width=style.CONSTR)
            p.point((x, y), color="ink")
        p.label((0.4, 6.9), r"\text{sum of squares } " + total, pos="right", size="scriptsize")
        p.caption = rf"$y = {b0:g} + {b1:g}x$" if b1 != 1 else r"$y = 1 + x$"

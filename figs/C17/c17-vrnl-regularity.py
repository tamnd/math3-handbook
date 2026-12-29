"""C17, Chapter 6, fig:vrnl-regularity. The two distances of metric regularity for F(x) = x^2 near (1, 1).

For the point (x, y) = (1.3, 1.2) the residual |y - x^2| = 0.49 is the vertical distance to the graph, and the
distance |x - sqrt y| = 0.2046 to F^{-1}(y) near 1 is the horizontal one. The program checks that their ratio is
1/(x + sqrt y), and that this ratio lies within 0.1 of 1/2 at the drawn point.
"""

import math

import numpy as np

from mhb.figlib import figure

X, Y = 1.3, 1.2
SY = math.sqrt(Y)
RES = abs(Y - X * X)
DIST = abs(X - SY)
assert abs(RES - 0.49) < 1e-12 and abs(DIST - 0.204555) < 1e-6
assert abs(DIST / RES - 1 / (X + SY)) < 1e-12
assert abs(DIST / RES - 0.5) < 0.1
O = (0.5, 0.45)

ALT = ("An upward curve, the graph of x squared, with a marked point (1, 1) on it. Below and right of it sits a marked "
       "point (x, y). A dashed vertical segment goes up from it to the curve, and a solid horizontal segment goes "
       "left from it to the curve.")


@figure("c17-vrnl-regularity", size=(2.9, 2.6), alt=ALT)
def regularity(c):
    c.view(0.4, 1.75, 0.35, 2.0)
    c.axes(0.5, 1.55, 0.45, 1.8, xlabel="x", ylabel="y", xticks=[1], yticks=[1], origin=O, over=0.0, zero="")
    xs = np.linspace(0.68, 1.33, 200)
    c.curve(list(zip(xs, xs * xs)), color="accent")
    c.helper((1, O[1]), (1, 1))
    c.helper((O[0], 1), (1, 1))
    c.point((1, 1), r=1.5)
    c.segment((X, Y), (X, X * X), color="ink", width=0.8, dash="dashed")
    c.segment((X, Y), (SY, Y), color="ink", width=0.8)
    c.point((X, Y), r=1.5)
    c.label((X, Y), "(x, y)", pos="right", size="footnotesize", gap=3)
    c.label((X, (Y + X * X) / 2), r"\lvert y - x^2 \rvert", pos="right", size="footnotesize", gap=3)
    c.label(((X + SY) / 2 + 0.06, Y), r"\lvert x - \sqrt y \rvert", pos="below", size="footnotesize", gap=3)
    c.label((1.33, 1.7689), "x^2", pos="right", size="footnotesize", color="accent", gap=3)

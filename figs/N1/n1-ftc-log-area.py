"""N1, Chapter 11, fig:ftc-log-area. The logarithm as the area under 1/t from 1 to x.

The graph of 1/t on [0.25, 4]. The region from 1 to x = 2.5 is shaded, and its area is l(2.5), about 0.9163. The
region from 0.4 to 1 is shaded in grey; with the orientation of the integral, l(0.4) = -(the area), about -0.9163,
since 0.4 = 1/2.5. The program checks that the two areas are equal with lower and upper sums in fractions, and
compares them with the float value of the logarithm.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style

X, Y = 2.5, 0.4


def sums(a, b, n):
    """The lower and upper sums of the decreasing function 1/t on [a, b] with n equal pieces."""
    w = (b - a) / n
    pts = [a + k * w for k in range(n + 1)]
    return sum(w / pts[k] for k in range(1, n + 1)), sum(w / pts[k - 1] for k in range(1, n + 1))


lo1, hi1 = sums(Fr(1), Fr(5, 2), 200)
lo2, hi2 = sums(Fr(2, 5), Fr(1), 200)
assert lo1 < math.log(2.5) < hi1 and lo2 < math.log(2.5) < hi2 and hi1 - lo1 < 0.01


@figure("n1-ftc-log-area", size=(WIDE, 2.0), aspect="auto", alt="The hyperbola y = 1 over t. The region under it from 1 to x, with x = 2.5 in this picture, is shaded in a light colour, and the region from 0.4 to 1 is shaded grey; the two regions have the same area.")
def log_area(c):
    c.axes(0, 4.2, 0, 2.8, xlabel="t", ylabel="y", xticks=[Y, 1, X], xticklabels=[r"$0.4$", r"$1$", r"$x$"], yticks=[1])
    ts = [1 + (X - 1) * i / 80 for i in range(81)]
    c.region([(1, 0)] + [(t, 1 / t) for t in ts] + [(X, 0)], k=0.7)
    ss = [Y + (1 - Y) * i / 80 for i in range(81)]
    c.region([(Y, 0)] + [(t, 1 / t) for t in ss] + [(1, 0)], color="grey", k=0.7)
    c.function(lambda t: 1 / t, 0.36, 4.1)
    c.segment((1, 0), (1, 1), color="ink", width=style.CONSTR)
    c.label((1.65, 0.3), r"\ell(x)", pos="center", size="footnotesize")
    c.label((0.7, 0.55), r"-\ell(0.4)", pos="center", size="footnotesize")
    c.label((3.6, 1 / 3.6), r"y = 1/t", pos="above", size="footnotesize")

"""P3, Chapter 6, fig:chf-taylor. The error of the Taylor polynomials of exp(ix) against the two bounds.

For n = 1 (panel a) and n = 2 (panel b), the solid curve is |exp(ix) - sum_{k <= n} (ix)^k / k!| on [0, 8]. The
dashed curve is |x|^{n+1} / (n+1)!, which is sharp near 0, and the dotted curve is 2 |x|^n / n!, which is smaller
for large x. The program checks that the error stays below the smaller bound at 401 points.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def err(n, x):
    s = sum((1j * x) ** k / math.factorial(k) for k in range(n + 1))
    return abs(cmath.exp(1j * x) - s)


def b1(n, x):
    return abs(x) ** (n + 1) / math.factorial(n + 1)


def b2(n, x):
    return 2 * abs(x) ** n / math.factorial(n)


assert all(err(n, 8 * j / 400) <= min(b1(n, 8 * j / 400), b2(n, 8 * j / 400)) + 1e-12
           for n in (1, 2) for j in range(401))

ALT = ("Two panels over x from 0 to 8. In each, a solid error curve stays below a dashed curve that is close to it "
       "near 0 and a dotted curve that grows more slowly. (a) n = 1, where the error is at most 2 |x|. (b) n = 2, "
       "where the error is at most |x|^2.")


@figure("p3-chf-taylor", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def taylor(a, b):
    for cv, n, top in ((a, 1, 10), (b, 2, 40)):
        cv.axes(0, 8, 0, top, xlabel="x", ylabel="", xticks=[2, 4, 6, 8], yticks=[top // 2, top], origin=(0, 0),
                over=0.5)
        cv.function(lambda x, n=n: b1(n, x), 0, 8, n=401, ymax=top, color="series2", width=0.7, dash="dashed")
        cv.function(lambda x, n=n: b2(n, x), 0, 8, n=401, ymax=top, color="series3", width=0.7, dash="dotted")
        cv.function(lambda x, n=n: err(n, x), 0, 8, n=401, color="series1", width=0.9)
        cv.caption = rf"$n = {n}$"
    a.label((4.35, 9.6), r"x^2/2", pos="left", size="footnotesize", color="series2")
    a.label((4.9, 9.8), r"2x", pos="right", size="footnotesize", color="series3")
    b.label((5.8, 38.0), r"x^3/6", pos="left", size="footnotesize", color="series2")
    b.label((6.2, 38.4), r"x^2", pos="right", size="footnotesize", color="series3")

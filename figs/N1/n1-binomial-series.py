"""N1, Chapter 15, fig:ps-binomial. The binomial series for the square root of 1 + x.

The partial sums of sum binom(1/2, n) x^n of degree 1, 2, 5 and 10 (series colours) and sqrt(1 + x) (black) on
[-1, 2]. On (-1, 1) they approach the function, slowly near x = -1, where the graph has a vertical tangent. Past
the dashed line x = 1 they swing away from the function, which is smooth there. The method: the program computes
the coefficients binom(1/2, n) as exact fractions, checks the first ones (1, 1/2, -1/8, 1/16, -5/128), the error
at x = 1/2 and the swing at x = 1.8.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

DEGS = (1, 2, 5, 10)
C = [Fraction(1)]
for k in range(1, 11):
    C.append(C[-1] * (Fraction(1, 2) - (k - 1)) / k)
assert C[:5] == [1, Fraction(1, 2), Fraction(-1, 8), Fraction(1, 16), Fraction(-5, 128)]


def s(n, x):
    return sum(float(C[k]) * x ** k for k in range(n + 1))


assert abs(s(10, 0.5) - math.sqrt(1.5)) < 1e-4 and abs(s(10, 1.8) - math.sqrt(2.8)) > 0.5

ALT = ("One panel. The black graph of the square root of 1 + x starts at 0 for x = -1 with a vertical tangent and "
       "rises slowly to about 1.7 at x = 2. Four polynomial curves follow it between -1 and 1; near -1 they stay "
       "above it, and to the right of a dashed vertical line at x = 1 the curves of degree 5 and 10 turn sharply "
       "away from it.")


@figure("n1-binomial-series", size=(FULL, 2.2), aspect="auto", alt=ALT)
def binomial(c):
    c.view(-1.45, 2.2, -0.6, 2.6)
    c.axes(-1.1, 2, -0.5, 2.4, xticks=[-1, -0.5, 0, 0.5, 1, 1.5, 2], yticks=[0.5, 1, 1.5, 2], origin=(-1.1, 0))
    for y0, y1 in ((-0.5, -0.3), (0.08, 2.4)):
        c.segment((1, y0), (1, y1), color="muted", width=style.CTRL, dash="dashed")
    for i, n in enumerate(DEGS):
        c.function(lambda x, n=n: s(n, x), -1, 2, ymax=2.5, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
    c.function(lambda x: math.sqrt(1 + x), -1, 2, n=400, color="ink", width=style.CURVE)
    c.label((2, s(1, 2)), "1", pos="right", color="series1", size="footnotesize", gap=2)
    c.label((2, s(2, 2)), "2", pos="right", color="series2", size="footnotesize", gap=2)
    c.label((2, s(5, 2)), "5", pos="right", color="series3", size="footnotesize", gap=2)
    c.label((1.83, -0.4), "10", pos="right", color="series4", size="footnotesize", gap=2)
    c.label((2, math.sqrt(3)), "\\sqrt{1 + x}", pos="right", size="footnotesize", gap=2)

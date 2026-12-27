"""N24, Chapter 1, fig:volt-iterated. The first three iterated kernels for k = 1, and their sum over all n.

k_n(t, s) = x^(n-1)/(n-1)! with x = t - s, and the resolvent kernel is e^x. The program checks the recursion
k_{n+1}(x) = integral of k_n over (0, x) with Simpson's rule, which is exact for these polynomials.
"""

import math

from mhb.figlib import FULL, figure


def k(n, x):
    return x ** (n - 1) / math.factorial(n - 1)


for _n in (1, 2, 3):
    for _x in (0.4, 1.0, 1.5):
        assert abs(k(_n + 1, _x) - _x / 6 * (k(_n, 0) + 4 * k(_n, _x / 2) + k(_n, _x))) < 1e-12
assert abs(sum(k(_n, 1.5) for _n in range(1, 25)) - math.exp(1.5)) < 1e-12

ALT = ("Four graphs over the difference t minus s from 0 to 1.6. The first kernel is the horizontal line at the height 1. "
       "The second is the straight line through the origin with the slope 1. The third is half of the square. It is below the second, and it crosses the first at about 1.41. "
       "The dashed sum of all kernels starts at 1 and rises to about 4.95.")


@figure("n24-volt-iterated", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def iterated(c):
    c.axes(0, 1.75, 0, 5, xlabel="t - s", ylabel="", xticks=[0.5, 1, 1.5], yticks=[1, 2, 3, 4], over=0.15)
    c.function(math.exp, 0, 1.6, n=200, color="ink", width=1.0, dash="dashed")
    for n, col, at, pos in ((1, "series1", 0.35, "above"), (2, "series2", 1.52, "above left"), (3, "series3", 1.5, "below right")):
        c.function(lambda x, n=n: k(n, x), 0, 1.6, n=200, color=col, width=1.3)
        if n > 1:
            c.label((at, k(n, at)), f"k_{n}", pos=pos, size="footnotesize", color=col, gap=3)
    c.label((1.3, 1), "k_1", pos="below", size="footnotesize", color="series1", gap=3)
    c.label((1.1, math.exp(1.1)), "r", pos="above left", size="footnotesize", gap=3)

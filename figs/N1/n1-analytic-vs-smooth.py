"""N1, Chapter 15, fig:ps-analytic-smooth. An analytic function and a smooth function that is not analytic.

(a) e^x (black) and its Taylor polynomials T_1, T_2 and T_4 at 0 on [-2, 2]; they approach e^x on the whole
interval. (b) g(x) = e^(-1/x^2) for x != 0 and g(0) = 0 (black). All its derivatives at 0 are 0, so all its
Taylor polynomials at 0 are the zero polynomial (drawn on the axis), and they miss g at every x != 0. The function
exp comes from Chapter 16; the program uses the library exponential only to draw. The method: the program checks
the Lagrange bound for T_4 on [-2, 2] and how flat g is near 0.
"""

import math

from mhb.figlib import FULL, figure, style

DEGS = (1, 2, 4)


def T(n, x):
    return sum(x ** k / math.factorial(k) for k in range(n + 1))


def g(x):
    return math.exp(-1 / (x * x)) if x != 0 else 0.0


assert abs(math.exp(2) - T(4, 2)) <= math.exp(2) * 2 ** 5 / math.factorial(5)
assert g(0.1) < 1e-40 and g(0.2) < 1e-10 and abs(g(1) - math.exp(-1)) < 1e-15

ALT = ("Two panels. On the left, the black graph of e^x rises from near 0 to about 7.4, and three polynomial curves "
       "follow it, the one of degree 4 almost on top of it. On the right, the black graph of e^(-1/x^2): it is flat "
       "and on the axis near 0 and rises on both sides toward 1, while the zero polynomial lies along the axis.")


@figure("n1-analytic-vs-smooth", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def analytic(a, b):
    a.axes(-2, 2, -1, 7.5, xticks=[-2, -1, 1, 2], yticks=[2, 4, 6], xticklabels=["-2", "", "1", "2"])
    a.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    for i, n in enumerate(DEGS):
        a.function(lambda x, n=n: T(n, x), -2, 2, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
        a.label((2, T(n, 2)), f"T_{n}", pos="right", color=f"series{i + 1}", size="footnotesize", gap=2)
    a.function(math.exp, -2, 2, color="ink", width=style.CURVE)
    a.label((1.55, math.exp(1.55)), "e^x", pos="left", size="footnotesize", gap=3)
    a.caption = "$e^x$, analytic"
    b.axes(-3, 3, 0, 1, xticks=[-3, -2, -1, 1, 2, 3], yticks=[0.5, 1])
    b.segment((-3, 0), (3, 0), color="series1", width=style.CURVE)
    b.function(g, -3, 3, n=400, color="ink", width=style.CURVE)
    b.label((2.4, g(2.4)), "g", pos="above", size="footnotesize", gap=3)
    b.label((-2.4, 0), "T_n = 0", pos="above", color="series1", size="footnotesize", gap=3)
    b.caption = "$e^{-1/x^2}$, smooth only"

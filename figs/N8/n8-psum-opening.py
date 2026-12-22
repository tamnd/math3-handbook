"""N8, Chapter 7, fig:psum-opening. The terms of two series with the sum pi coth(pi) = 3.1533481.

Left: 1/(1 + n^2) for |n| <= 10. Right: pi e^{-2 pi |k|} for |k| <= 3; the middle term is pi, and the terms k = 1
and k = -1 are 0.00587 each. The program checks both sums: the right one from |k| <= 6, and the left one from
|n| <= N = 2000 with the rest between 2/(N + 1) and 2/N.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def f(n):
    return 1 / (1 + n * n)


def g(k):
    return PI * math.exp(-2 * PI * abs(k))


S = PI / math.tanh(PI)
assert round(S, 7) == 3.1533481 and abs(sum(g(k) for k in range(-6, 7)) - S) < 1e-13
N = 2000
rest = S - sum(f(n) for n in range(-N, N + 1))
assert 2 / (N + 1) - 1e-9 < rest < 2 / N
assert round(g(1), 5) == 0.00587 and g(0) == PI

ALT = ("Two panels of vertical bars with dots at the top. Left: the terms 1/(1 + n^2) for n from -10 to 10, 1 at "
       "n = 0, 1/2 at n = 1 and n = -1, and falling slowly on both sides. Right: the terms pi e^(-2 pi |k|) for k "
       "from -3 to 3, a bar of height pi at k = 0 and dots that cannot be told from the axis at the other integers.")


@figure("n8-psum-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-10.8, 10.8, 0, 1.1, xlabel="n", ylabel="", xticks=[-10, -5, 0, 5, 10], yticks=[1], over=0.35,
              zero="", halo=("y1",))
    for n in range(-10, 11):
        left.segment((n, 0), (n, f(n)), color="series1", width=0.9)
        left.point((n, f(n)), r=1.3, color="series1")
    left.caption = r"$\frac{1}{1 + n^2}$"
    right.axes(-3.6, 3.6, 0, 3.4, xlabel="k", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[1, 2, 3], over=0.2,
               zero="", halo=("y1", "y2", "y3"))
    for k in range(-3, 4):
        right.segment((k, 0), (k, g(k)), color="series2", width=0.9)
        right.point((k, g(k)), r=1.3, color="series2")
    right.label((0, PI), r"\pi", pos="right", size="scriptsize", color="series2", gap=4)
    right.caption = r"$\pi e^{-2\pi|k|}$"

"""P2, Chapter 1, fig:desc-order-stats (03-desc-order.md). Densities of order statistics of 10 uniform values.

U_(k) of 10 independent uniform values on (0, 1) has the Beta(k, 11 - k) density
10! / ((k - 1)! (10 - k)!) u^(k-1) (1 - u)^(10 - k). The figure draws k = 1, 3, 5, 8, 10 and marks the means
k / 11 on the axis. The program checks by a Riemann sum that each density has the area 1 and the mean k / 11.
"""

from math import factorial

import numpy as np

from mhb.figlib import FULL, figure, style

N, KS = 10, (1, 3, 5, 8, 10)


def dens(k):
    c = factorial(N) / (factorial(k - 1) * factorial(N - k))
    return lambda u: c * u ** (k - 1) * (1 - u) ** (N - k)


U = np.linspace(0, 1, 200001)
for k in KS:
    f = dens(k)(U)
    assert abs(np.trapezoid(f, U) - 1) < 1e-6 and abs(np.trapezoid(U * f, U) - k / (N + 1)) < 1e-6

ALT = ("Five density curves on the interval from 0 to 1. The curve of the minimum starts at height 10 at 0 and "
       "falls fast; the curve of the maximum is its mirror image at 1. Three humps in between peak near 0.22, 0.44 "
       "and 0.78. Ticks on the axis mark the means k/11.")


@figure("p2-desc-order-stats", size=(FULL, 2.1), aspect="auto", alt=ALT)
def order_stats(a):
    a.axes(0, 1, 0, 10, xlabel="u", ylabel="", xticks=[0.5, 1], yticks=[2, 4, 6, 8, 10], zero="0", over=0.04)
    for k in KS:
        a.function(dens(k), 0, 1, n=400, color="accent" if k in (1, N) else "ink",
                   width=style.CURVE if k in (1, N) else style.VECTOR)
        m = k / (N + 1)
        a.tick((m, 0), (0, 1), length=5.0, color="muted")
    a.label((0.06, 7.2), r"U_{(1)}", pos="right", size="footnotesize", color="accent")
    a.label((0.94, 7.2), r"U_{(10)}", pos="left", size="footnotesize", color="accent")
    for k, x in ((3, 0.2), (5, 0.44), (8, 0.7)):
        a.label((x, dens(k)(x)), rf"U_{{({k})}}", pos="above", size="footnotesize")

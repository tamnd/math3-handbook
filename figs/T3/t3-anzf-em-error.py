"""T3, Chapter 2, fig:anzf-em-error. The error of the finite sum for zeta(1/2 + 100i) against N.

For K = 1, 5 and 10 the sum of eq:anzf-zeta-em without the remainder is computed for N = 2, ..., 100 and compared with
the value for N = 62 and K = 12 of the helper module. The program checks the errors of the table in ex:anzf-zeta-hundred. The vertical
axis is the logarithm of the error to the base 10, cut at 10^4 and at 10^(-12), where rounding starts."""

import math

from mhb.figlib import WIDE, figure

from _anzf import finite_sum

S = 0.5 + 100j
TRUE = finite_sum([S], 80, 12)[0]
ERR = {K: {N: abs(finite_sum([S], N, K)[0] - TRUE) for N in range(2, 101)} for K in (1, 5, 10)}
for K, N, want in ((5, 20, 0.0135), (5, 40, 2.4e-6), (10, 20, 1.33e-3), (10, 40, 2.7e-10)):
    assert abs(ERR[K][N] / want - 1) < 0.02

ALT = ("Three curves for N from 2 to 100 with a logarithmic vertical axis from 10 to the power -12 to 10 to the power 4. "
       "To the left of a thin vertical line at N = 15.9 the curves for K = 5 and K = 10 are far above the curve for "
       "K = 1. To the right of it all fall. At N = 40 they are near 0.004, 2 times 10 to the -6 and 3 times 10 to the "
       "-10.")


@figure("t3-anzf-em-error", size=(WIDE + 0.3, 2.3), aspect="auto", alt=ALT)
def em_error(c):
    c.axes(0, 100, -12, 4, xlabel="N", ylabel="", origin=(0, -12), xticks=[20, 40, 60, 80, 100],
           yticks=[-12, -8, -4, 0, 4], yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1", "10^{4}"], over=3, zero="")
    x = 100 / (2 * math.pi)
    c.construction((x, -12), (x, 4))
    for K, color, dash in ((1, "series1", "solid"), (5, "series2", "dashed"), (10, "series3", "dotted")):
        pts = [(N, math.log10(e)) for N, e in ERR[K].items() if 1e-12 < e < 1e4]
        c.curve(pts, color=color, dash=dash, width=1.2)
    c.label((80, -2.6), "K = 1", pos="center", size="small", color="series1")
    c.label((80, -7.6), "K = 5", pos="center", size="small", color="series2")
    c.label((36, -10.6), "K = 10", pos="center", size="small", color="series3")

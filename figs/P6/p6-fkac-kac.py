"""P6, Chapter 12, fig:fkac-kac. Kac's transform against a simulation.

The transform 1/sqrt(1 + lambda) of eq:fkac-kac-transform with alpha = 1 on [0, 10], and the estimates
E e^{-lambda T A_1} of KacSimulated (examples/P6/feynmankac) with the seed 127 at lambda = 0.5, 1, 2, 4 and 8, with
bars of two standard errors: 4000 paths with 2^12 steps, the grid fraction A_1 of each, and an exponential time T of
mean 1 for each path from the Source with the seed 128. The program checks that each dot lies above the curve by 1.7
to 2.4 standard errors.
"""

import math

from mhb.figlib import WIDE, figure

from _fkac import curve, kac_simulated

LAMBDAS = (0.5, 1, 2, 4, 8)
MEAN, SE, _ = kac_simulated(127, 1 << 12, 4000, 1.0, LAMBDAS)
Z = [(m - 1 / math.sqrt(1 + lam)) / s for lam, m, s in zip(LAMBDAS, MEAN, SE)]

assert all(1.65 <= z < 2.45 for z in Z) and round(min(Z), 1) == 1.7 and round(max(Z), 1) == 2.4
assert abs(MEAN[0] - 0.8218) < 5e-5 and abs(MEAN[-1] - 0.3473) < 5e-5

ALT = ("A decreasing curve over lambda from 0 to 10, from 1 at lambda = 0 down to about 0.30 at lambda = 10. Five "
       "dots at lambda = 0.5, 1, 2, 4 and 8, each with a short vertical bar, lie a little above the curve; the curve "
       "passes just below the lower end of each bar or through it.")


@figure("p6-fkac-kac", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def kac(c):
    c.axes(0, 10, 0, 1.05, xlabel=r"\lambda", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.25, 0.5, 0.75, 1],
           over=0.3, zero="0")
    c.curve(curve(lambda lam: 1 / math.sqrt(1 + lam), 0, 10, 300), color="series1", width=1.0)
    for lam, m, s in zip(LAMBDAS, MEAN, SE):
        lo, hi = round(m - 2 * s, 4), round(m + 2 * s, 4)
        c.segment((lam, lo), (lam, hi), color="series2", width=0.6)
        for y in (lo, hi):
            c.segment((lam - 0.08, y), (lam + 0.08, y), color="series2", width=0.6)
        c.point((lam, round(m, 4)), color="series2", r=1.3)

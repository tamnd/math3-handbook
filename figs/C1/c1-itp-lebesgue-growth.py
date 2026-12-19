"""C1, Chapter 3, fig:itp-lebesgue-growth. The Lebesgue constants of equispaced and Chebyshev points against n.

For n = 1, ..., 50 the program computes Lambda_n for the n + 1 equispaced points of [-1, 1] and for the Chebyshev
points cos(j pi/n), by sampling the Lebesgue function in each gap. The curves beside them are the asymptotic forms
2^(n+1)/(e n log n) and (2/pi) log n + 0.9625 of Section 3.5. The program checks that the ratio of Lambda_n to its
asymptotic form of the equispaced points lies between 0.84 and 0.87 for n >= 20 and grows for n >= 30 (it tends to 1,
slowly, since the next term of the expansion is smaller by a factor of order 1/log n), that the Chebyshev constants stay below (2/pi) log(n + 1) + 1 and differ from (2/pi) log n + 0.9625 by less than 0.02 for n >= 10.
"""

import math

from _c1 import logaxes
from _itp import chebyshev, equispaced, lebesgue
from mhb.figlib import FULL, figure, style

NS = list(range(1, 51))
LE = {n: lebesgue(equispaced(n), 600) for n in NS}
LC = {n: lebesgue(chebyshev(n), 600) for n in NS}


def asym_e(n):
    return 2 ** (n + 1) / (math.e * n * math.log(n))


def asym_c(n):
    return 2 / math.pi * math.log(n) + 0.9625


assert all(0.84 < LE[n] / asym_e(n) < 0.87 for n in NS if n >= 20)
assert all(LE[n + 1] / asym_e(n + 1) > LE[n] / asym_e(n) for n in range(30, 50))
assert all(LC[n] <= 2 / math.pi * math.log(n + 1) + 1 for n in NS)
assert all(abs(LC[n] - asym_c(n)) < 0.02 for n in NS if n >= 10)

ALT = ("A plot of the Lebesgue constant against n from 1 to 50 on a scale of powers of ten from 1 to 10^14. The black "
       "dots, for equally spaced points, rise along a nearly straight line to about 4 times 10^12 at n = 50, and a thin dashed "
       "line, the asymptotic form, runs just above them. The accent dots, for Chebyshev points, stay just above 1 "
       "and rise only to about 3.5, along a thin dashed curve that grows like the logarithm of n.")


@figure("c1-itp-lebesgue-growth", size=(FULL, 2.2), aspect="auto", alt=ALT)
def growth(c):
    logaxes(c, 0, 50, 0, 14, xlabel="n", ylabel="", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 2, 4, 6, 8, 10, 12, 14],
            xlog=False, xticklabels=["0", "10", "20", "30", "40", "50"], over=1.2)
    c.polyline([(n, math.log10(asym_e(n))) for n in NS if n >= 3], color="muted", width=style.CONSTR, dash="dashed")
    c.polyline([(n, math.log10(asym_c(n))) for n in NS if n >= 2], color="muted", width=style.CONSTR, dash="dashed")
    for n in NS:
        c.point((n, math.log10(LE[n])), r=1.2)
        c.point((n, math.log10(LC[n])), r=1.2, color="accent")
    c.label((50, math.log10(LE[50])), r"\text{equispaced}", pos="left", size="footnotesize", gap=6, halo=True)
    c.label((50, math.log10(LC[50])), r"\text{Chebyshev}", pos="above left", size="footnotesize", color="accent")

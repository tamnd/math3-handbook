"""P6, Chapter 8, fig:mrep-chaos. The chaos expansion of F = e^{B_1 - 1/2} = sum_n He_n(B_1) / n!.

(a) The variance 1/n! of the chaos of order n of F, for n = 0, ..., 6. (b) The partial sums sum_{k <= n} 1/k! of the
variances, for n = 0, ..., 8, against E F^2 = e, the dashed line. The program checks the values 2.5, 2.7083 and
2.7182788 of the functions Factorial and PartialE of examples/P6/representation.
"""

import math

from mhb.figlib import FULL, figure

VAR = [1 / math.factorial(n) for n in range(9)]
PART = [sum(VAR[: n + 1]) for n in range(9)]

assert math.isclose(PART[2], 2.5) and math.isclose(PART[4], 2.708333333, rel_tol=1e-9)
assert math.isclose(PART[8], 2.7182787698, rel_tol=1e-10) and math.isclose(math.e - PART[8], 3.0586e-6, rel_tol=1e-4)

ALT = ("Two panels. The first one is a bar chart over the orders 0 to 6: the bars have the heights 1, 1, 0.5, about "
       "0.17, about 0.04, and two thin slivers for the orders 5 and 6. The second one shows dots at the partial sums "
       "1, 2, 2.5, 2.67, 2.71 and so on for the orders 0 to 8, joined by a line, rising to a dashed horizontal line "
       "at e, about 2.718, on which the dots seem to sit from the order 4 on.")


@figure("p6-mrep-chaos", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def chaos(a, b):
    a.axes(-0.5, 6.5, 0, 1.1, xlabel="n", ylabel="1/n!", xticks=range(7), yticks=[0.5, 1], over=0.3,
           origin=(-0.5, 0), zero="")
    for n in range(7):
        a.region([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, VAR[n]), (n - 0.3, VAR[n])], color="series1", k=0.6,
                 edge="series1")
    b.axes(-0.5, 8.5, 0, 3, xlabel="n", ylabel="", xticks=[0, 2, 4, 6, 8], yticks=[1, 2], over=0.3,
           origin=(-0.5, 0), zero="")
    b.path([(-0.5, math.e), (8.5, math.e)], color="muted", width=0.5, dash="dashed")
    b.label((8.5, math.e), "e", pos="above left", color="muted")
    b.path([(n, PART[n]) for n in range(9)], color="series2", width=0.6)
    for n in range(9):
        b.point((n, PART[n]), color="series2", r=1.4)

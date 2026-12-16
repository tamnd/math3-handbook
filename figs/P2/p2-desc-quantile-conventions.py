"""P2, Chapter 1, fig:desc-quantile-conventions (03-desc-order.md). Two sample quantile functions of 1, 2, 4, 7, 11.

The step function is p -> x_(ceil(5p)), continuous from the left, with jumps at the multiples of 1/5. The broken
line joins the points ((k - 1)/4, x_(k)), the linear rule of the package describe. The program checks the values
quoted in the caption: both give 4 at p = 1/2, and at p = 0.3 the step gives 2 and the line gives 2.4.
"""

import math

from mhb.figlib import FULL, figure, style

X = [1, 2, 4, 7, 11]
N = len(X)


def step(p):
    return X[max(1, math.ceil(N * p - 1e-12)) - 1]


def linear(p):
    h = (N - 1) * p
    k = min(int(h), N - 2)
    return X[k] + (h - k) * (X[k + 1] - X[k])


assert step(0.5) == 4 and abs(linear(0.5) - 4) < 1e-12
assert step(0.3) == 2 and abs(linear(0.3) - 2.4) < 1e-12

ALT = ("Over p from 0 to 1, a step function with the levels 1, 2, 4, 7 and 11 that jumps at 0.2, 0.4, 0.6 and "
       "0.8, and a dashed broken line from (0, 1) through (0.25, 2), (0.5, 4) and (0.75, 7) to (1, 11). Both pass "
       "through (0.5, 4). At p = 0.3 the step is at 2 and the line at 2.4.")


@figure("p2-desc-quantile-conventions", size=(FULL, 2.1), aspect="auto", alt=ALT)
def conventions(a):
    a.axes(0, 1, 0, 12, xlabel="p", ylabel="", xticks=[0.2, 0.4, 0.6, 0.8, 1.0], yticks=[1, 2, 4, 7, 11],
           over=0.04, zero="0")
    for k, x in enumerate(X):
        a.segment((k / N, x), ((k + 1) / N, x), color="series1", width=style.CURVE)
        a.point((k / N, x), color="series1", hollow=True, r=1.5)
        a.point(((k + 1) / N, x), color="series1", r=1.5)
    a.curve([(k / (N - 1), x) for k, x in enumerate(X)], color="series2", width=style.VECTOR, dash="dashed")
    a.helper((0.3, 0), (0.3, linear(0.3)))
    a.point((0.3, linear(0.3)), color="series2", r=1.3)
    a.label((0.3, linear(0.3)), "2.4", pos="above left", size="footnotesize")
    a.label((0.92, 11), r"x_{(\lceil 5p \rceil)}", pos="above", size="footnotesize", color="series1")
    a.label((0.86, 9.8), r"\text{linear}", pos="left", size="footnotesize", color="series2")

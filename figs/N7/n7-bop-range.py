"""N7, Chapter 3, fig:bop-range. The step 1_[1/2, 1] and the ramps F_n of the range of V.

F_n is 0 up to 1/2, rises linearly to 1 at 1/2 + 1/n, and stays 1 after. It is V f_n with f_n = n on
[1/2, 1/2 + 1/n] and 0 elsewhere, so ||f_n|| = sqrt(n), while ||F_n - step|| = 1/sqrt(3n). The program checks both
norms by the midpoint rule, and F_n = V f_n by the trapezoid rule.
"""

import math

from mhb.figlib import figure

N = 48000
MID = [(i + 0.5) / N for i in range(N)]


def step(x):
    return 1.0 if x >= 0.5 else 0.0


def ramp(n):
    return lambda x: min(1.0, max(0.0, n * (x - 0.5)))


def f(n):
    return lambda x: float(n) if 0.5 <= x <= 0.5 + 1 / n else 0.0


for n in (4, 8, 16):
    F = ramp(n)
    gap = math.sqrt(sum((F(x) - step(x)) ** 2 for x in MID) / N)
    assert abs(gap - 1 / math.sqrt(3 * n)) < 1e-6
    assert abs(math.sqrt(sum(f(n)(x) ** 2 for x in MID) / N) - math.sqrt(n)) < 1e-6
    for x in (0.3, 0.5 + 0.5 / n, 0.9):
        assert abs(sum(f(n)(y) for y in MID if y < x) / N - F(x)) < 1e-3

ALT = ("On the interval from 0 to 1, a step that is 0 up to x = 1/2 and 1 after it, drawn thick. Three ramps start "
       "at 0 at x = 1/2 and rise along straight lines to 1, reaching it at x = 3/4, 5/8 and 9/16. The steepest ramp "
       "is closest to the step.")


@figure("n7-bop-range", size=(3.4, 2.2), aspect="auto", alt=ALT)
def range_fig(c):
    c.axes(0, 1.1, 0, 1.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1], over=0.06)
    c.segment((0, 0), (0.5, 0), color="ink", width=1.6)
    c.segment((0.5, 1), (1, 1), color="ink", width=1.6)
    for i, n in enumerate((4, 8, 16)):
        c.path([(0, 0), (0.5, 0), (0.5 + 1 / n, 1), (1, 1)], color=f"series{i + 1}", width=0.9,
               dash=["dashed", "solid", "dashed"][i])
    c.label((0.5 + 0.5 / 4, 0.5), "F_4", pos="right", size="scriptsize", color="series1", gap=2)
    c.label((0.5 + 0.5 / 16, 0.5), "F_{16}", pos="left", size="scriptsize", color="series3", gap=3)
    c.label((0.8, 1), r"\mathbb{1}_{[1/2, 1]}", pos="above", size="scriptsize", gap=2)

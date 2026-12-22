"""C9, Chapter 1, fig:secd-majority. The error of a majority vote against the number of runs.

One run is right with probability 0.6. The program computes the exact probability that at most half of n runs are
right, in whole numbers, for odd n, and Hoeffding's bound exp(-2 n/100). It asserts that the bound holds, that it
is under 2^-40 from n = 1387 on, and that the exact error is under 2^-40 at 1217 and not at 1215.
"""

from fractions import Fraction as F
from math import comb, log, log2

from mhb.figlib import figure, style


def error(n):
    return F(sum(comb(n, j) * 3 ** j * 2 ** (n - j) for j in range(n // 2 + 1)), 5 ** n)


def lg(x):
    return log2(x.numerator) - log2(x.denominator)


NS = [1] + list(range(51, 1500, 50))
EXACT = {n: lg(error(n)) for n in NS}
BOUND = -2 / 100 / log(2)                         # log2 of the bound, for one run
assert all(EXACT[n] <= BOUND * n for n in NS)
assert BOUND * 1387 < -40 < BOUND * 1386
assert error(1217) < F(1, 2 ** 40) <= error(1215)

ALT = ("Two falling lines over the number of runs from 1 to 1500, with the error on a logarithmic scale. The upper "
       "one, dashed, is Hoeffding's bound; it crosses the level 2 to the minus 40 at 1387 runs. The lower one, the "
       "exact error, crosses it at 1217 runs.")


@figure("c9-secd-majority", size=(4.8, 2.4), aspect="auto", alt=ALT)
def majority(c):
    c.axes(0, 1560, -52, 3, xlabel="n", ylabel="", xticks=(500, 1000, 1500), yticks=(-40, -20, 0),
           yticklabels=("2^{-40}", "2^{-20}", "1"), origin=(0, -52), zero="", over=0.0)
    c.segment((0, -40), (1540, -40), color="muted", width=style.CTRL, dash="dashed")
    c.path([(n, EXACT[n]) for n in NS], color="series1", width=style.CURVE)
    c.path([(0, 0), (1500, BOUND * 1500)], color="series2", width=style.CURVE, dash="dashed")
    c.point((1217, -40), color="ink")
    c.point((1387, -40), color="ink")
    c.label((1217, -40), "1217", pos="below left", size="footnotesize")
    c.label((1387, -40), "1387", pos="above right", size="footnotesize")
    c.text((640, BOUND * 640), "Hoeffding's bound", pos="above right", size="footnotesize", color="series2")
    c.text((560, EXACT[551]), "exact error", pos="below left", size="footnotesize", color="series1")

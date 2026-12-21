"""D4, Chapter 6, fig:drch-lemma. The two terms of the lemma of dependent random choice against t.

The example is a graph with n = 1000 vertices and average degree d = 300, with r = 2 and m = 20. The first term is
d^t / n^(t-1) = 1000 (0.3)^t, the mean size of the common neighborhood. The second term is C(1000, 2) (0.02)^t, the
bound on the mean number of bad pairs inside it. The method: the program draws both terms on a logarithmic axis for
real t in [1, 6], computes the difference exactly with fractions at t = 1, ..., 6, and checks that it is negative for
t = 1, 2 and largest at t = 3, with value 23.004.
"""

import math
from fractions import Fraction as F
from math import comb

from mhb.figlib import FULL, figure

N, D, R, M = 1000, 300, 2, 20


def first(t):
    return N * (D / N) ** t


def second(t):
    return comb(N, R) * (M / N) ** t


def diff(t):
    return F(D) ** t / F(N) ** (t - 1) - comb(N, R) * F(M, N) ** t


TS = range(1, 7)
assert diff(1) < 0 and diff(2) < 0
BEST = max(TS, key=diff)
assert BEST == 3 and diff(3) == F(23004, 1000)
assert abs(first(3) - 27) < 1e-9 and abs(second(3) - 3.996) < 1e-9

XS = [1 + i / 50 for i in range(251)]
ALT = ("A plot of two falling lines against t from 1 to 6, on a logarithmic vertical axis from 0.0001 to 10000. "
       "The mean size of the common neighborhood starts at 300 and falls slowly. The bound on the bad pairs starts "
       "near 10000 and falls fast. The lines cross between t = 2 and t = 3. At t = 3 the gap is largest: "
       "27 against 4.0.")


@figure("d4-drch-lemma", size=(FULL, 2.3), aspect="auto", alt=ALT)
def lemma(c):
    c.axes(1, 6.3, -4.6, 4.3, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-4, -2, 0, 2, 4],
           yticklabels=["0.0001", "0.01", "1", "100", "10000"], origin=(1, -4.6))
    c.curve([(x, math.log10(first(x))) for x in XS], color="series1")
    c.curve([(x, math.log10(second(x))) for x in XS], color="series2")
    for t in TS:
        c.point((t, math.log10(first(t))), color="series1", r=1.8)
        c.point((t, math.log10(second(t))), color="series2", r=1.8)
    c.segment((BEST, math.log10(second(BEST))), (BEST, math.log10(first(BEST))), color="ink", width=1.2)
    c.label((4.5, math.log10(first(4.5)) + 0.2), r"d^t / n^{t-1}", pos="above right", size="footnotesize",
            color="series1")
    c.label((4.4, math.log10(second(4.4)) + 0.2), r"\binom{n}{2} (m/n)^t", pos="above right", size="footnotesize",
            color="series2")
    c.label((BEST, math.log10(first(BEST))), r"27 - 4.0 = 23.0", pos="above right", size="footnotesize",
            color="ink")

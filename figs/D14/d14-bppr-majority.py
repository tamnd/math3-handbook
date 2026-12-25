"""D14, Chapter 5, fig:bppr-majority. The exact error of a majority vote and the bound of Hoeffding.

Each run is wrong with probability 1/3. The error of k runs is a sum of binomial terms, computed with fractions.
"""

from fractions import Fraction
from math import comb, exp, log10

from mhb.figlib import WIDE, figure

LAST = 99


def error(k):
    return sum(comb(k, i) * Fraction(1, 3)**i * Fraction(2, 3)**(k - i) for i in range((k + 1) // 2, k + 1))


ERR = {k: float(error(k)) for k in range(1, LAST + 1, 2)}
assert abs(ERR[1] - 1 / 3) < 1e-12
assert all(ERR[k] <= exp(-k / 18) for k in ERR) and all(ERR[k + 2] < ERR[k] for k in range(1, LAST - 1, 2))
LOW = -4
assert LOW < log10(ERR[LAST]) < LOW + 1

ALT = ("A graph with the number of runs from 1 to 99 on the horizontal axis and the error from 1 down to 0.0001 "
       "on a logarithmic axis. The dots of the exact error start at 1/3 and fall almost on a line to less than "
       "0.001 at 99 runs. The line of the bound starts at 1 and falls to about 0.004. It is always above the "
       "dots.")


@figure("d14-bppr-majority", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def majority(c):
    c.axes(0, 105, LOW, 0.3, xlabel="k", ylabel="", xticks=[1, 21, 41, 61, 81, 99], yticks=[0, -1, -2, -3, -4],
           yticklabels=["1", "10^{-1}", "10^{-2}", "10^{-3}", "10^{-4}"], origin=(0, LOW), zero="", over=0.0)
    c.segment((0, 0), (100, log10(exp(-100 / 18))), width=1.0)
    c.scatter([(k, log10(e)) for k, e in ERR.items()], color="accent", r=1.5)
    c.label((62, -62 / 18 * log10(exp(1)) + 0.1), "e^{-k/18}", pos="above right", size="footnotesize")
    c.text((38, log10(ERR[39]) - 0.25), "exact error", pos="below left", size="footnotesize")

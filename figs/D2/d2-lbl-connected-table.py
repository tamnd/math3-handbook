"""D2, Chapter 8, fig:lbl-connected-table. All graphs and connected graphs on [n], on a log scale.

The method: the program computes the connected counts c_n with the recurrence of @thm:lbl-connected-graphs,
c_n = 2^binom(n,2) - sum_{k<n} binom(n-1, k-1) c_k 2^binom(n-k,2), checks the values 1, 1, 4, 38, 728, 26704,
1866256, 251548592, and plots log10 of both counts for n = 1 to 8. It checks that the share of the connected graphs
for n = 8 is 93.7 per cent.
"""

import math
from math import comb

from mhb.figlib import WIDE, figure, style

N = 8
ALL = [2 ** comb(n, 2) for n in range(N + 1)]
CON = [0] * (N + 1)
for n in range(1, N + 1):
    CON[n] = ALL[n] - sum(comb(n - 1, k - 1) * CON[k] * ALL[n - k] for k in range(1, n))
assert CON[1:] == [1, 1, 4, 38, 728, 26704, 1866256, 251548592]
assert round(100 * CON[8] / ALL[8], 1) == 93.7

ALT = ("A chart with n from 1 to 8 across and log base 10 of the count up the side, from 0 to 9. Two series of "
       "points joined by lines: the number of all graphs on n labels, 2 to the power n choose 2, and the number of "
       "connected graphs. The connected count is lower at first, 4 against 8 for n = 3, but the two series almost "
       "meet by n = 8, where 251548592 of the 268435456 graphs are connected.")


@figure("d2-lbl-connected-table", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def table(c):
    c.axes(0.5, N + 0.5, 0, 9, xlabel="n", ylabel=r"\log_{10}", xticks=list(range(1, N + 1)),
           yticks=[0, 3, 6, 9])
    pa = [(n, math.log10(ALL[n])) for n in range(1, N + 1)]
    pc = [(n, math.log10(CON[n])) for n in range(1, N + 1)]
    c.polyline(pa, color="series1", width=style.VECTOR)
    c.polyline(pc, color="series2", width=style.VECTOR, dash="dashed")
    for p in pa:
        c.point(p, color="series1", r=1.8)
    for p in pc:
        c.point(p, color="series2", r=1.8, hollow=True)
    c.label((5.2, math.log10(ALL[6])), r"2^{\binom{n}{2}}", pos="above left", size="footnotesize", color="series1")
    c.label((5.6, math.log10(CON[5])), r"c_n", pos="below right", size="footnotesize", color="series2")

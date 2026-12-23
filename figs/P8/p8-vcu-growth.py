"""P8, Chapter 9, fig:vcu-growth. All subsets, the bound of Sauer and Shelah for d = 3, and the count for half-planes.

The program checks the values of the text for N = 3, 4, 10 and 20, and c(N) = 2(1 + (N - 1) + (N - 1)(N - 2)/2).
"""

import math

from mhb.figlib import FULL, figure

N = range(1, 21)
FULLSET = {n: 2**n for n in N}
SAUER = {n: sum(math.comb(n, k) for k in range(4)) for n in N}
COUNT = {n: n * n - n + 2 for n in N}
assert all(COUNT[n] == 2 * sum(math.comb(n - 1, k) for k in range(3)) for n in N)
assert all(COUNT[n] <= SAUER[n] <= FULLSET[n] for n in N)
assert [COUNT[n] for n in (3, 4, 10, 20)] == [8, 14, 92, 382]
assert [SAUER[n] for n in (3, 4, 10, 20)] == [8, 15, 176, 1351]
assert FULLSET[20] == 1048576 and all(FULLSET[n] == SAUER[n] == COUNT[n] for n in (1, 2, 3))

ALT = ("A graph with a logarithmic vertical axis for N from 1 to 20. The number of all subsets is a straight line up to "
       "about one million. The bound and the count for half-planes bend and end at 1,351 and 382.")


@figure("p8-vcu-growth", size=(0.75 * FULL, 2.1), aspect="auto", alt=ALT)
def growth(c):
    lg = math.log10
    c.axes(0, 20, 0, 6.2, xlabel="N", ylabel="", xticks=[5, 10, 15, 20], yticks=[2, 4, 6],
           yticklabels=["10^2", "10^4", "10^6"], over=0.4)
    for data, color, dash in ((FULLSET, "ink", "dotted"), (SAUER, "ink", "solid"), (COUNT, "accent", "solid")):
        c.curve([(n, lg(data[n])) for n in N], color=color, width=1.0 if color == "ink" else 1.4, dash=dash)
    c.label((13, lg(2**13)), "2^N", pos="above left", size="footnotesize")
    c.label((15.4, lg(SAUER[15])), r"\sum_{k \le 3} \binom Nk", pos="above", size="footnotesize", gap=3)
    c.label((16, lg(COUNT[16])), "c(N)", pos="below", color="accent", size="footnotesize", gap=4)

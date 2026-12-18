"""N6, Chapter 5, fig:lint-counting. A series as an integral for the counting measure.

The sequence a_n = 1/n^2 for n = 1, ..., 12, each drawn as a column of width 1 centred at n. The program checks that
the partial sum of the first 12 terms is within 1/12 of pi^2/6, since the tail is less than 1/12.
"""

import math

from mhb.figlib import FULL, figure

N = 12
A = [1 / n ** 2 for n in range(1, N + 1)]
assert 0 < math.pi ** 2 / 6 - sum(A) < 1 / N

ALT = ("Twelve columns of width 1 standing at the points 1 to 12 of the x-axis. Their heights are 1, 1/4, 1/9 and so "
       "on, so they shrink fast. A dot marks the top of each column.")


@figure("n6-lint-counting", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def counting(p):
    p.axes(0, N + 0.8, 0, 1.1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 6, 8, 10, 12], yticks=[0.25, 0.5, 1],
           yticklabels=["1/4", "1/2", "1"], over=0.2)
    for n, a in enumerate(A, start=1):
        p.region([(n - 0.5, 0), (n + 0.5, 0), (n + 0.5, a), (n - 0.5, a)], color="accent", k=0.7, edge="accent",
                 width=0.5)
        p.point((n, a), r=1.4)
    p.label((7, 0.6), r"\sum_n a_n = \pi^2/6", size="footnotesize")

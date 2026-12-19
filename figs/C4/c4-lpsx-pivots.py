"""C4, Chapter 5, fig:lpsx-pivots. On random problems the simplex method takes few pivots.

For each m = 5, 10, ..., 40 the program draws 10 random problems: maximize c x subject to A x <= b and x >= 0, with
A an m x m matrix of integers from 1 to 9, b of integers from 10 to 99 and c of integers from 1 to 9 (a fixed
seed). In standard form each has m rows and 2m columns, and the slack basis at the origin is feasible. The program
solves each problem by the tableau simplex method of _c4lp with Dantzig's rule and with Bland's rule, checks that
both rules reach the same optimal value, and plots the mean number of pivots. The means grow slowly with m: at most
about 9 for Dantzig's rule and about 23 for Bland's rule at m = 40, while the number of bases there is
C(80, 40), about 10^23."""

import math
import random

from _c4lp import Tableau
from mhb.figlib import WIDE, figure

MS = list(range(5, 45, 5))
RNG = random.Random(5)
MEAN = {"dantzig": [], "bland": []}
for m in MS:
    counts = {"dantzig": [], "bland": []}
    for _ in range(10):
        A = [[RNG.randint(1, 9) for _ in range(m)] + [1 if k == i else 0 for k in range(m)] for i in range(m)]
        b = [RNG.randint(10, 99) for _ in range(m)]
        c = [-RNG.randint(1, 9) for _ in range(m)] + [0] * m
        values = []
        for rule in counts:
            t = Tableau(A, b, c, range(m, 2 * m))
            assert t.solve(rule) == "optimal"
            counts[rule].append(t.pivots)
            values.append(t.value())
        assert values[0] == values[1]
    for rule in counts:
        MEAN[rule].append(sum(counts[rule]) / len(counts[rule]))
assert max(MEAN["dantzig"]) <= 12 and max(MEAN["bland"]) <= 35
assert all(d <= bl for d, bl in zip(MEAN["dantzig"], MEAN["bland"]))
assert 10 ** 23 < math.comb(80, 40) < 2 * 10 ** 23

ALT = ("Mean pivot counts of the simplex method on random problems with m rows and 2m columns, for m from 5 to 40. "
       "The accent points of Dantzig's rule stay below about 10; the black points of Bland's rule rise to about 25. "
       "Both grow slowly and roughly in proportion to m.")


@figure("c4-lpsx-pivots", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def pivots(c):
    c.axes(0, 42, 0, 32, xlabel="m", ylabel="", xticks=[10, 20, 30, 40], yticks=[10, 20, 30], over=1.5)
    c.polyline(list(zip(MS, MEAN["dantzig"])), color="accent", width=0.8)
    c.polyline(list(zip(MS, MEAN["bland"])), color="ink", width=0.8)
    for m, d, bl in zip(MS, MEAN["dantzig"], MEAN["bland"]):
        c.point((m, d), color="accent")
        c.point((m, bl))
    c.text((40, MEAN["dantzig"][-1]), "Dantzig", pos="right", size="footnotesize", color="accent", gap=5)
    c.text((40, MEAN["bland"][-1]), "Bland", pos="right", size="footnotesize", gap=5)
    c.text((1.5, 30), "mean pivots", pos="right", size="footnotesize")

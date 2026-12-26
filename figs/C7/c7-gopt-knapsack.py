"""C7, Chapter 1, fig:gopt-knapsack. The scheme for the knapsack problem on the five things of Section 1.8.

The things have the values 36, 23, 29, 14, 41 and the weights 7, 4, 6, 3, 8, the limit is 15 and epsilon is 1/2. The
program computes K = 4.1, the rounded values 8, 5, 7, 3, 10 and the last row of the value table, and it checks that the
largest rounded value with a least weight of at most 15 is 18."""

from fractions import Fraction

from mhb.figlib import FULL, figure

VALUES, WEIGHTS, LIMIT = [36, 23, 29, 14, 41], [7, 4, 6, 3, 8], 15
K = Fraction(1, 2) * max(VALUES) / 5
ROUND = [int(v / K) for v in VALUES]
assert K == Fraction(41, 10) and ROUND == [8, 5, 7, 3, 10]
assert all(0 <= v - K * r < K for v, r in zip(VALUES, ROUND))
least = {0: 0}
for r, w in zip(ROUND, WEIGHTS):
    for p, l in list(least.items()):
        least[p + r] = min(least.get(p + r, 99), l + w)
least = dict(sorted(least.items()))
assert least == {0: 0, 3: 3, 5: 4, 7: 6, 8: 7, 10: 8, 11: 10, 12: 10, 13: 11, 15: 12, 16: 14, 17: 14, 18: 15, 20: 17,
                 21: 18, 22: 18, 23: 19, 25: 21, 26: 22, 28: 24, 30: 25, 33: 28}
BEST = max(p for p, l in least.items() if l <= LIMIT)
assert BEST == 18

ALT = ("Left: five pairs of bars for the things 1 to 5. The hollow bars show the values 36, 23, 29, 14 and 41. The "
       "filled bars show 4.1 times the rounded value: 32.8, 20.5, 28.7, 12.3 and 41. Right: points with the rounded "
       "value p from 0 to 33 and the least weight: "
       + ", ".join(f"({p}, {l})" for p, l in least.items())
       + ". A dashed line at the weight 15. The point (18, 15) on the line is a square.")


@figure("c7-gopt-knapsack", size=(FULL, 2.2), panels=2, aspect="auto", ratios=(1, 1.3), alt=ALT)
def knapsack(a, b):
    a.view(0.2, 5.9, -5, 47)
    a.axes(0.4, 5.7, 0, 45, xlabel="i", ylabel="", origin=(0.4, 0), zero="", xticks=[1, 2, 3, 4, 5],
           yticks=[10, 20, 30, 40])
    for i, (v, r) in enumerate(zip(VALUES, ROUND), 1):
        a.polygon([(i - 0.32, 0), (i, 0), (i, v), (i - 0.32, v)], color="ink", width=0.6)
        t = float(K * r)
        a.polygon([(i, 0), (i + 0.32, 0), (i + 0.32, t), (i, t)], color="ink", fill="accent", width=0.6)
    b.view(-2, 37, -3.3, 31)
    b.axes(0, 35, 0, 30, xlabel="p", ylabel="", origin=(0, 0), zero="0", xticks=[5, 10, 15, 20, 25, 30],
           yticks=[5, 10, 15, 20, 25])
    b.segment((0, LIMIT), (34, LIMIT), color="accent", width=0.8, dash="dashed")
    for p, l in least.items():
        if p == BEST:
            b.polygon([(p - 0.6, l - 0.75), (p + 0.6, l - 0.75), (p + 0.6, l + 0.75), (p - 0.6, l + 0.75)],
                      color="accent", fill="accent", width=0.4)
        else:
            b.point((p, l), r=1.6)

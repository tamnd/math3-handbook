"""S21, Chapter 11, fig:rvr-dice (02-rvr-distribution.md).

The distribution of the sum S of two dice: P(S = s) = (6 - |s - 7|) / 36 for s = 2, ..., 12, counted from the 36
outcomes. The chart is symmetric about 7.
"""
from itertools import product

from mhb.figlib import FULL, figure, tint

COUNT = {s: 0 for s in range(2, 13)}
for r, b in product(range(1, 7), repeat=2):
    COUNT[r + b] += 1
assert all(COUNT[s] == 6 - abs(s - 7) for s in COUNT) and sum(COUNT.values()) == 36


@figure("s21-rvr-dice", size=(FULL * 0.8, 2.2), aspect="auto", alt="A bar chart of the sum of two dice. The sums 2 to 12 are on the horizontal axis. The bars rise in equal steps from 1/36 at the sum 2 to 6/36 at the sum 7, then fall in equal steps to 1/36 at the sum 12.")
def dice(c):
    c.axes(1.2, 12.8, 0, 6, xlabel="s", ylabel="", xticks=range(2, 13), yticks=range(1, 7),
           yticklabels=[f"\\frac{{{k}}}{{36}}" for k in range(1, 7)], origin=(1.2, 0), zero="")
    for s, n in COUNT.items():
        c.polygon([(s - 0.32, 0), (s + 0.32, 0), (s + 0.32, n), (s - 0.32, n)], fill=tint("accent", 0.6), color="accent")

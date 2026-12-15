"""S21, Chapter 7, fig:eql-sums (04-eql-model.md).

The number of pairs of two dice with each sum s from 2 to 12. The counts are 6 - |s - 7|: 1, 2, 3, 4, 5, 6, 5, 4,
3, 2, 1, and they add up to 36.
"""
from mhb.figlib import FULL, figure

counts = {s: sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s) for s in range(2, 13)}
assert all(counts[s] == 6 - abs(s - 7) for s in counts) and sum(counts.values()) == 36
W = 0.7


@figure("s21-eql-sums", size=(FULL * 0.75, 2.0), alt="A bar chart of the sums of two dice from 2 to 12. The bars have heights 1, 2, 3, 4, 5, 6, 5, 4, 3, 2 and 1, so the bar for 7 is the tallest and the bars for 2 and 12 are the shortest.")
def sums(c):
    c.axes(1, 13, 0, 6.4, xlabel=r"\text{sum}", ylabel="", xticks=list(range(2, 13)), yticks=list(range(1, 7)),
           zero="")
    for s, n in counts.items():
        c.region([(s - W / 2, 0), (s + W / 2, 0), (s + W / 2, n), (s - W / 2, n)], color="accent", k=0.55,
                 edge="ink")

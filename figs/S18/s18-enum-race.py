"""S18, Chapter 6, fig:enum-race (05-enum-series.md).

The sums s_j = 1 + 1 + 1/2! + ... + 1/j! (open dots) and the amounts a_n = (1 + 1/n)^n (filled dots) for
j, n = 1..8, with the dashed line y = e.
"""
import math

from mhb.figlib import FULL, figure

S = [(j, sum(1 / math.factorial(k) for k in range(j + 1))) for j in range(1, 9)]
A = [(n, (1 + 1 / n) ** n) for n in range(1, 9)]
assert [round(v, 3) for _, v in A] == [2.0, 2.25, 2.37, 2.441, 2.488, 2.522, 2.546, 2.566]
assert S[1][1] == 2.5 and math.e - S[5][1] < 0.0003 and math.e - A[7][1] > 0.15
assert all(s[1] >= a[1] for s, a in zip(S, A))


@figure("s18-enum-race", size=(FULL * 0.85, 2.3), aspect="auto", alt="Two rows of eight points. The open dots for the sums s_j start at 2 and 2.5, and from j = 4 on they sit on a dashed line at e. The filled dots for the amounts a_n rise slowly from 2 to about 2.57 and stay well below the line.")
def fig(c):
    c.axes(0, 8.6, 1.9, 2.8, xlabel=r"j,\ n", ylabel="", origin=(0, 1.9), zero="", xticks=list(range(1, 9)),
           yticks=[2, 2.2, 2.4, 2.6, 2.8])
    c.segment((0, math.e), (8.6, math.e), color="muted", dash="dashed")
    c.label((8.6, math.e), r"e", pos="right", color="muted")
    c.points(S, color="series1", hollow=True, r=2.0)
    c.points(A, color="series2", r=1.7)
    c.label((8, S[7][1]), r"s_j", pos="above", color="series1", size="footnotesize")
    c.label((8, A[7][1]), r"a_n", pos="below", color="series2", size="footnotesize")

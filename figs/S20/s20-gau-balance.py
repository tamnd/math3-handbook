"""S20, Chapter 3, fig:gau-balance (03-gau-arith-series.md).

The terms 4, 7, ..., 22 of an arithmetic sequence as dots (k, a_k) for k = 1..7, with the mean (4 + 22)/2 = 13 as a
dashed line. A thin segment joins each dot to the line, and its length is written beside it: 9, 6, 3, 0, 3, 6, 9.
The distances below and above cancel, so the sum is 7 * 13 = 91.
"""
from mhb.figlib import FULL, figure

a = [4 + 3 * k for k in range(7)]
M = (a[0] + a[-1]) / 2
assert M == 13 and sum(a) == 91 == 7 * M and sum(x - M for x in a) == 0


@figure("s20-gau-balance", size=(FULL * 0.85, 2.3), aspect="auto", alt="Seven dots for the terms 4, 7, 10, 13, 16, 19 and 22 above the numbers 1 to 7. A dashed line at height 13 is the mean. Thin segments join the dots to the line: 9 and 6 and 3 below the line on the left, 3 and 6 and 9 above it on the right.")
def balance(c):
    c.axes(0, 7.6, 0, 24, xlabel="n", ylabel="a_n", xticks=range(1, 8), yticks=[5, 10, 15, 20])
    c.segment((0, M), (7.6, M), color="muted", dash="dashed")
    c.label((7.6, M), "13", pos="right", size="footnotesize")
    for k, v in enumerate(a, start=1):
        if v != M:
            c.segment((k, M), (k, v), color="accent", width=0.6)
            c.label((k, (v + M) / 2), str(int(abs(v - M))), pos="right", size="scriptsize", color="accent")
        c.point((k, v), color="accent", r=2.2)

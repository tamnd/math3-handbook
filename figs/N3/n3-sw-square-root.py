"""N3, Chapter 14, fig:sw-square-root.

The errors sqrt(t) - p_n(t) on [0, 1] for n = 1, 2, 4, 8, 16, where p_0 = 0 and p_(n+1) = p_n + (t - p_n^2)/2,
with the bounds 2/(n + 1) as dashed lines in the same colours.

The method: the program evaluates the iteration on a grid that is dense near 0 (t = s^2), checks the largest
errors 0.5, 0.2590, 0.1336, 0.0681, 0.0344, and checks that they lie below the bounds. The horizontal axis is
sqrt(t), which spreads out the points near t = 0.
"""

import math

from mhb.figlib import FULL, figure


def p(n, t):
    v = 0.0
    for _ in range(n):
        v += (t - v * v) / 2
    return v


NS = (1, 2, 4, 8, 16)
COLS = ("series1", "series2", "series3", "series4", "series5")
TS = [(j / 20000) ** 2 for j in range(20001)]
ERR = {n: max(math.sqrt(t) - p(n, t) for t in TS) for n in NS}
assert [round(ERR[n], 4) for n in NS] == [0.5, 0.259, 0.1336, 0.0681, 0.0344]
assert all(ERR[n] <= 2 / (n + 1) for n in NS)
ALT = ("Five error curves over [0, 1], plotted against the square root of t, all starting at 0. The top one rises to 0.5 at t = 1. The other four are "
       "humps that rise fast, peak near the left end and fall slowly; each is lower than the one before and peaks "
       "closer to 0. Dashed horizontal lines in the same colours mark the bounds 2/(n+1).")


@figure("n3-sw-square-root", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def square_root(a):
    a.axes(0, 1.08, 0, 0.75, xlabel=r"\sqrt t", ylabel="", xticks=[0.5, 1], yticks=[0.25, 0.5],
           xticklabels=[r"\tfrac12", "1"], yticklabels=[r"\tfrac14", r"\tfrac12"])
    for n, col in zip(NS, COLS):
        a.function(lambda x, n=n: x - p(n, x * x), 0, 1, n=500, color=col, width=1.0)
        bnd = 2 / (n + 1)
        if bnd < 0.75:
            a.segment((0, bnd), (1, bnd), color=col, width=0.7, dash="dashed")
    for n, col in zip(NS, COLS):
        xpk = math.sqrt(max(TS, key=lambda t: math.sqrt(t) - p(n, t)))
        if n <= 4:
            a.label((xpk, ERR[n]), f"n = {n}" if n == 1 else str(n), pos="above", size="footnotesize",
                    color=col, math=False)
        else:
            top = (0.03 if n == 16 else 0.11, 0.165)
            a.segment(top, (xpk, ERR[n]), color=col, width=0.4)
            a.label(top, str(n), pos="above", size="footnotesize", color=col, math=False)

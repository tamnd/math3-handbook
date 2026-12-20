"""N7, Chapter 5, fig:omap-graph. The functions f_n(x) = sin(nx)/n and their derivatives cos(nx) on [0, pi].

||f_n||_inf = 1/n tends to 0, while ||f_n'||_inf = 1 for each n. So d/dx is not bounded from C^1[0, pi] with the sup
norm into C[0, pi]. Its graph is still closed: if f_n -> f and f_n' -> g uniformly, then f' = g. The program checks the
two norms on a grid.
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 4, 16)
GRID = [math.pi * i / 4000 for i in range(4001)]
for n in NS:
    assert abs(max(abs(math.sin(n * x) / n) for x in GRID) - 1 / n) < 1e-6
    assert abs(max(abs(math.cos(n * x)) for x in GRID) - 1) < 1e-12

ALT = ("Two panels on the interval from 0 to pi. Left: the graphs of sin(nx)/n for n = 1, 4 and 16, waves whose height "
       "shrinks to 0 as n grows. Right: their derivatives cos(nx), waves of height 1 that oscillate faster and faster "
       "and do not shrink.")


@figure("n7-omap-graph", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def graph(left, right):
    xt, xl = [math.pi / 2, math.pi], [r"\tfrac{\pi}{2}", r"\pi"]
    left.axes(0, 3.35, -1.1, 1.1, xlabel="x", ylabel="", xticks=xt, xticklabels=xl,
              yticks=[-1, 1], over=0.1, zero="")
    right.axes(0, 3.35, -1.1, 1.1, xlabel="x", ylabel="", xticks=xt, xticklabels=xl,
               yticks=[-1, 1], over=0.1, zero="")
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        left.function(lambda x, n=n: math.sin(n * x) / n, 0, math.pi, n=600, color=col, width=0.9)
        right.function(lambda x, n=n: math.cos(n * x), 0, math.pi, n=900, color=col,
                       width=0.9 if n < 16 else 0.5)
    left.label((math.pi / 2, 1), "n = 1", pos="above right", size="scriptsize", color="series1", gap=1)
    left.label((math.pi / 8, 0.25), "n = 4", pos="above right", size="scriptsize", color="series2", gap=1)
    left.caption = r"$f_n(x) = \sin(nx)/n$, $\lVert f_n \rVert_\infty = 1/n$"
    right.caption = r"$f_n'(x) = \cos(nx)$, $\lVert f_n' \rVert_\infty = 1$"

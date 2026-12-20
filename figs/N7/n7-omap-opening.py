"""N7, Chapter 5, fig:omap-opening. The difference quotients T_k f = k (f(1/k) - f(0)) on [0, 1].

On the polynomials with the sup norm on [0, 1], T_k p tends to p'(0) for each p, so the family is bounded at each
point. For p(x) = x - x^2 the values are 1 - 1/k. For f(x) = sqrt(x), a function of C[0, 1] that is not a polynomial,
T_k f = sqrt(k) grows without bound. The left panel draws f with the secants from (0, 0) to (1/k, f(1/k)) for k = 1, 4
and 16, of the slopes 1, 2 and 4. The program checks these values.
"""

import math

from mhb.figlib import FULL, figure

KS = (1, 4, 16)
KMAX = 20


def T(k, f):
    return k * (f(1 / k) - f(0))


def p(x):
    return x - x * x


for k in range(1, KMAX + 1):
    assert abs(T(k, math.sqrt) - math.sqrt(k)) < 1e-12
    assert abs(T(k, p) - (1 - 1 / k)) < 1e-12

ALT = ("Two panels. Left: the graph of the square root on the interval from 0 to 1, with three segments from the "
       "origin to the points of the graph above 1, 1/4 and 1/16, of the slopes 1, 2 and 4. Right: for k from 1 to 20, "
       "dots for T_k of the square root, which grow like the square root of k, and dots for T_k(p) with p(x) = x - x^2, "
       "which rise to the dashed line at height 1.")


@figure("n7-omap-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(0, 1.08, 0, 1.12, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], yticks=[0.25, 0.5, 1], over=0.04,
              zero="")
    left.function(math.sqrt, 0, 1, n=400, color="ink", width=1.0)
    for n, k in enumerate(KS):
        col = f"series{n + 1}"
        left.segment((0, 0), (1 / k, 1 / math.sqrt(k)), color=col, width=0.9)
        left.point((1 / k, 1 / math.sqrt(k)), r=1.3, color=col)
    left.label((0.6, math.sqrt(0.6)), r"\sqrt{x}", pos="above left", size="scriptsize", gap=2)
    left.label((1 / 4, 1 / 2), "k = 4", pos="right", size="scriptsize", color="series2", gap=4)
    left.label((1, 1), "k = 1", pos="right", size="scriptsize", color="series1", gap=3)
    left.caption = r"$\sqrt{x}$ and its secants over $[0, 1/k]$, $k = 1, 4, 16$"
    right.axes(0, KMAX + 0.8, 0, 4.8, xlabel="k", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[1, 2, 3, 4],
               over=0.3, zero="")
    right.segment((0, 1), (KMAX + 0.8, 1), color="muted", width=0.5, dash="dashed")
    for k in range(1, KMAX + 1):
        right.point((k, math.sqrt(k)), r=1.4, color="series1")
        right.point((k, T(k, p)), r=1.3, color="series2", hollow=True)
    right.label((14, math.sqrt(14)), r"T_k \sqrt{x} = \sqrt{k}", pos="above left", size="scriptsize",
                color="series1", gap=3)
    right.label((12, 1), "T_k p = 1 - 1/k", pos="below", size="scriptsize", color="series2", gap=4)
    right.caption = r"$T_k \sqrt{x}$ and $T_k p$ for $p(x) = x - x^2$"

"""D4, Chapter 1, fig:fmm-union. The union bound for the property S_k.

For k = 2, 3 and 4 the panels draw log10 of f_k(n) = C(n, k)(1 - 2^-k)^(n-k) against n, the bound on the probability
that a random tournament on n players lacks S_k. The bound is below 1 from n = 21, 91 and 311 on, which the program
finds and marks with a dot; the dashed line is the level 1. The program checks these three values of n and that f_k
stays below 1 after them up to the end of each panel.
"""

import math

from mhb.figlib import FULL, figure


def logf(k, n):
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + (n - k) * math.log1p(-2.0 ** -k)) / \
        math.log(10)


RANGE = {2: 40, 3: 160, 4: 500}
FIRST = {}
for k, top in RANGE.items():
    FIRST[k] = next(n for n in range(k + 1, top) if logf(k, n) < 0)
    assert all(logf(k, n) < 0 for n in range(FIRST[k], top + 1))
assert FIRST == {2: 21, 3: 91, 4: 311}
YLIM = {2: (-2, 1, [-2, 0, 1]), 3: (-4, 3, [-4, 0, 2]), 4: (-5, 5, [-4, 0, 4])}

ALT = ("Three panels for k = 2, 3 and 4. In each, a curve rises from the left, reaches a peak and falls, crossing a "
       "dashed horizontal line at the level 1, that is 0 on the logarithmic scale, at n = 21, 91 and 311 in turn, "
       "where a dot marks the crossing.")


@figure("d4-fmm-union", size=(FULL, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def union(a, b, c):
    for pan, k in zip((a, b, c), (2, 3, 4)):
        top, (y0, y1, yt) = RANGE[k], YLIM[k]
        step = {2: 10, 3: 40, 4: 100}[k]
        labels = ["$1$" if t == 0 else f"$10^{{{t}}}$" for t in yt]
        xt = list(range(step, top, step))
        pan.axes(0, top / step, y0, y1, xlabel="n", ylabel="", xticks=[x / step for x in xt],
                 xticklabels=[str(x) for x in xt], yticks=yt, yticklabels=labels, origin=(0, y0),
                 zero="", over=0.3)
        pts = [(n / step, logf(k, n)) for n in range(k, top + 1)]
        pan.polyline([(x, y) for x, y in pts if y >= y0], color="series1", width=1.0)
        pan.segment((0, 0), (top / step, 0), color="muted", dash="dashed", width=0.5)
        pan.point((FIRST[k] / step, logf(k, FIRST[k])), color="series2", r=2.0)
        pan.caption = f"$k = {k}$: below 1 from $n = {FIRST[k]}$"

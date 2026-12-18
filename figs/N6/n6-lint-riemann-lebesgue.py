"""N6, Chapter 5, fig:lint-riemann-lebesgue. A Riemann sum cuts the domain, a Lebesgue sum cuts the range.

f(x) = 1 + sin(3x)/2 + x/4 on [0, 3]. Left: 12 columns of width 1/4 at the minimum of f on each column. Right: the
slabs [(k - 1)/4, k/4] filled over the set {f >= k/4}, which is the region under the staircase floor(4f)/4. Slabs
alternate between two series colours. The program checks that both sums lie below the area 4.44 and within 0.4
of it, and that some slabs are filled over two intervals.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(3 * x) / 2 + x / 4


M = 6000
MID = [3 * (i + 0.5) / M for i in range(M)]
XS = [3 * i / M for i in range(M + 1)]
AREA = sum(f(x) for x in MID) * 3 / M
COLS = [(c / 4, (c + 1) / 4, min(f(c / 4 + j / 400) for j in range(101))) for c in range(12)]
RSUM = sum(v / 4 for _, _, v in COLS)


def runs(k):
    out, i = [], 0
    while i < M:
        if f(MID[i]) >= k / 4:
            j = i
            while j + 1 < M and f(MID[j + 1]) >= k / 4:
                j += 1
            out.append((XS[i], XS[j + 1]))
            i = j + 1
        else:
            i += 1
    return out


SLABS = {k: runs(k) for k in range(1, 9)}
LSUM = sum(0.25 * (b - a) for v in SLABS.values() for a, b in v)
assert RSUM < AREA and LSUM < AREA and AREA - RSUM < 0.4 and AREA - LSUM < 0.4, (RSUM, LSUM, AREA)
assert max(len(v) for v in SLABS.values()) == 2

ALT = ("Two panels with the same wavy graph over the interval from 0 to 3. Left: twelve thin vertical columns under "
       "the graph, each as high as the lowest point of the graph above it. Right: horizontal slabs of height 1/4 "
       "stacked under the graph. Each slab covers the parts of the axis where the graph is above it, so the upper "
       "slabs break into several pieces.")


@figure("n6-lint-riemann-lebesgue", size=(FULL * 0.95, 2.2), panels=2, aspect="auto", alt=ALT)
def rl(a, b):
    for p in (a, b):
        p.axes(0, 3.1, 0, 2.3, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2], over=0.2)
    for i, (x0, x1, v) in enumerate(COLS):
        col = "series1" if i % 2 == 0 else "series2"
        a.region([(x0, 0), (x1, 0), (x1, v), (x0, v)], color=col, k=0.55, edge=col, width=0.4)
    for k, pieces in SLABS.items():
        col = "series1" if k % 2 == 0 else "series2"
        for x0, x1 in pieces:
            b.region([(x0, (k - 1) / 4), (x1, (k - 1) / 4), (x1, k / 4), (x0, k / 4)], color=col, k=0.55, edge=col,
                     width=0.4)
    for p in (a, b):
        p.function(f, 0, 3, n=300, color="ink", width=1.1)
    a.caption = "Riemann: columns"
    b.caption = "Lebesgue: slabs"

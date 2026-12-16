"""P2, Chapter 1, fig:desc-histogram-bins (06-desc-density.md). Three histograms of one mixture sample.

The sample is 200 values from the mixture 0.6 N(0, 0.5^2) + 0.4 N(2, 0.5^2) (numpy default_rng, seed 1: first 200
uniform values choose the part, then 200 values from each normal law). The bins start at -1.5 and have the widths
0.1, 0.5 and 2. The heights are counts / (n h), so each histogram has the area 1, which the program checks. The true
density is dashed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 200
RNG = np.random.default_rng(1)
PICK = RNG.random(N) < 0.6
XS = np.where(PICK, RNG.normal(0, 0.5, N), RNG.normal(2, 0.5, N))
LEFT, RIGHT = -1.5, 4.5
assert XS.min() > LEFT and XS.max() < RIGHT


def f(x):
    g = lambda m: math.exp(-((x - m) / 0.5) ** 2 / 2) / (0.5 * math.sqrt(2 * math.pi))
    return 0.6 * g(0) + 0.4 * g(2)


def bars(h):
    k = int(round((RIGHT - LEFT) / h))
    edges = LEFT + h * np.arange(k + 1)
    counts, _ = np.histogram(XS, bins=edges)
    assert counts.sum() == N
    return edges, counts / (N * h)


ALT = ("Three histograms of the same 200 values over x from -1.5 to 4.5, each with a dashed two-peaked density "
       "curve. (a) Narrow bins of width 0.1: ragged bars. (b) Bins of width 0.5: two peaks, near 0 and near 2. "
       "(c) Bins of width 2: three wide blocks that hide the two peaks.")


@figure("p2-desc-histogram-bins", size=(FULL, 1.6), panels=3, share=False, aspect="auto", alt=ALT)
def histograms(a, b, c):
    for p, h in zip((a, b, c), (0.1, 0.5, 2.0)):
        edges, heights = bars(h)
        assert abs((heights * h).sum() - 1) < 1e-12
        p.axes(LEFT, RIGHT, 0, 0.8, xlabel="x", ylabel="", xticks=[0, 2, 4], yticks=[0.4, 0.8],
               origin=(LEFT, 0), zero="", over=0.3)
        for x0, x1, y in zip(edges[:-1], edges[1:], heights):
            if y > 0:
                p.region([(x0, 0), (x1, 0), (x1, y), (x0, y)], color="accent", k=0.7, edge="accent",
                         width=style.CONSTR)
        p.function(f, LEFT, RIGHT, color="ink", width=style.VECTOR, dash="dashed")
        p.caption = rf"$h = {h:g}$"
    assert max(bars(0.1)[1]) < 0.8 + 0.3

"""P2, Chapter 1, fig:desc-glivenko-grid (05-desc-glivenko.md). The grid of the Glivenko-Cantelli proof for k = 5.

F is the standard normal distribution function. The levels j/5 give t_j = F^{-1}(j/5), and the boxes
[t_{j-1}, t_j] x [(j-1)/5, j/5] are shaded, cut at x = -3 and x = 3. The step function is F_n of 40 simulated
standard normal values (numpy default_rng, seed 66). For this sample each of the five intervals holds 8 values,
so F_n stays in the boxes; the program checks it.
"""

from statistics import NormalDist

import numpy as np

from mhb.figlib import FULL, figure, style

ND = NormalDist()
K, N = 5, 40
T = [ND.inv_cdf(j / K) for j in range(1, K)]
EDGES = [-3.0] + T + [3.0]
XS = np.sort(np.random.default_rng(66).standard_normal(N))
assert XS.min() > -3 and XS.max() < 3
COUNTS = [int(((XS > EDGES[j]) & (XS <= EDGES[j + 1])).sum()) for j in range(K)]
assert COUNTS == [8] * K

ALT = ("An S-shaped normal distribution function over x from -3 to 3. Dashed lines at the heights 0.2, 0.4, 0.6 "
       "and 0.8 meet the curve and drop to the points t1 to t4 on the x axis. Five shaded boxes, one between each "
       "two neighbouring points, hold the curve. A step function with 40 steps stays inside the boxes.")


@figure("p2-desc-glivenko-grid", size=(FULL, 2.3), aspect="auto", alt=ALT)
def grid(a):
    a.axes(-3, 3, 0, 1, xlabel="x", ylabel="", xticks=T, xticklabels=[f"t_{j}" for j in range(1, K)],
           yticks=[j / K for j in range(1, K + 1)], yticklabels=[r"\frac15", r"\frac25", r"\frac35", r"\frac45", "1"],
           origin=(-3, 0), zero="", over=0.2)
    for j in range(K):
        x0, x1, y0, y1 = EDGES[j], EDGES[j + 1], j / K, (j + 1) / K
        a.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent")
    for j, t in enumerate(T, start=1):
        a.helper((-3, j / K), (t, j / K))
        a.helper((t, 0), (t, j / K))
    a.function(ND.cdf, -3, 3, color="ink", width=style.VECTOR, dash="dashed")
    pts = [(-3.0, 0.0)]
    for i, x in enumerate(XS):
        pts += [(float(x), i / N), (float(x), (i + 1) / N)]
    pts.append((3.0, 1.0))
    a.curve(pts, color="accent", width=style.CURVE)
    a.label((1.6, ND.cdf(1.6)), "F", pos="below right", size="footnotesize")
    a.label((-1.8, 0.06), "F_n", pos="above", size="footnotesize", color="accent")

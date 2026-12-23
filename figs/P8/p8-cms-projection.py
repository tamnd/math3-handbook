"""P8, Chapter 3, fig:cms-projection. The lengths sqrt(n/m) |Px| for a random projection from dimension 1000.

By the proof of thm:cms-projection |Px|^2 has the law of U/(U + V) with independent chi-squared variables U and V with
m and n - m degrees of freedom, so 20,000 values are drawn from them. The program checks the three standard deviations.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, SIZE = 1000, 20000
rng = np.random.default_rng(6)
VALUES = {}
for m, sd in ((10, 0.220), (50, 0.097), (250, 0.039)):
    u, v = rng.chisquare(m, SIZE), rng.chisquare(N - m, SIZE)
    VALUES[m] = np.sqrt(N / m * u / (u + v))
    assert math.isclose(VALUES[m].std(), sd, rel_tol=0.02)
    assert math.isclose(VALUES[m].mean(), 1, abs_tol=0.03)

ALT = ("Three histograms around the value 1. The one for m = 10 is low and wide, from 0.3 to 1.8. The one for m = 50 is "
       "higher, from 0.7 to 1.35. The one for m = 250 is a narrow peak from 0.87 to 1.13.")


@figure("p8-cms-projection", size=(0.85 * FULL, 2.0), aspect="auto", alt=ALT)
def projection(c):
    c.axes(0.2, 1.9, 0, 11.2, xlabel="", ylabel="", xticks=[0.5, 1, 1.5], yticks=[5, 10], origin=(0.2, 0), over=0.03)
    edges = 0.2 + 0.02 * np.arange(86)
    for m, col, x in ((10, "series3", 1.32), (50, "series2", 1.1), (250, "series1", 1.04)):
        h, _ = np.histogram(VALUES[m], bins=edges, density=True)
        pts = []
        for x0, x1, y in zip(edges[:-1], edges[1:], h):
            pts += [(float(x0), float(y)), (float(x1), float(y))]
        c.curve(pts, color=col, width=1.0)
        y = float(h[int((x - 0.2) / 0.02)])
        c.label((x + 0.02, y + 0.7 * (m == 10)), f"m = {m}", pos="right", color=col, size="footnotesize")

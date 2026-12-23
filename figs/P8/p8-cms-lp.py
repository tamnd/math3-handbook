"""P8, Chapter 3, fig:cms-lp. The norms of Gaussian vectors in dimension 1000, divided by their means.

The program draws 20,000 vectors, computes the norms for p = 1, 2, 4 and infinity, and checks the four relative
standard deviations of the caption.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, SIZE = 1000, 20000
rng = np.random.default_rng(12)
rows = []
for _ in range(20):
    y = np.abs(rng.standard_normal((SIZE // 20, N)))
    rows.append(np.stack([y.sum(axis=1), np.sqrt((y**2).sum(axis=1)), (y**4).sum(axis=1) ** 0.25, y.max(axis=1)]))
VALUES = np.concatenate(rows, axis=1)
VALUES /= VALUES.mean(axis=1, keepdims=True)
assert np.allclose(VALUES.std(axis=1), (0.024, 0.022, 0.026, 0.098), rtol=0.03)

ALT = ("Four histograms around the value 1. Those for p = 1, 2 and 4 are narrow peaks of nearly the same form, from "
       "about 0.92 to 1.09. The one for p = infinity is much lower and wider, from 0.77 to 1.5, with a longer side on "
       "the right.")


@figure("p8-cms-lp", size=(0.9 * FULL, 2.0), aspect="auto", alt=ALT)
def lp(c):
    c.axes(0.72, 1.55, 0, 19.5, xlabel="", ylabel="", xticks=[0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5], yticks=[5, 10, 15],
           origin=(0.72, 0), over=0.03)
    edges = 0.72 + 0.01 * np.arange(83)
    styles = (("p = 1", "series1", "solid"), ("p = 2", "ink", "dashed"), ("p = 4", "series2", "solid"),
              (r"p = \infty", "series3", "solid"))
    for k, (v, (name, col, dash)) in enumerate(zip(VALUES, styles)):
        h, _ = np.histogram(v, bins=edges, density=True)
        pts = []
        for x0, x1, y in zip(edges[:-1], edges[1:], h):
            pts += [(float(x0), float(y)), (float(x1), float(y))]
        c.curve(pts, color=col, width=0.9, dash=dash)
        if k < 3:
            c.segment((1.12, 17 - 3 * k), (1.16, 17 - 3 * k), color=col, width=0.9, dash=dash)
            c.label((1.165, 17 - 3 * k), name, pos="right", color=col, size="footnotesize")
        else:
            c.label((1.16, float(h[43]) + 1.1), name, pos="right", color=col, size="footnotesize")

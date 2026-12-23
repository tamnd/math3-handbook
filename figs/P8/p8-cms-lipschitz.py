"""P8, Chapter 3, fig:cms-lipschitz. Four 1-Lipschitz functions of the same 20,000 Gaussian vectors in dimension 1000.

The functions are the largest coordinate, the distance to the cube [-1, 1]^n, the sum of the absolute values divided
by sqrt(n), and the length. The program checks the means and the standard deviations against the table of the section.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

N, SIZE = 1000, 20000
rng = np.random.default_rng(3)
rows = []
for _ in range(20):
    x = rng.standard_normal((SIZE // 20, N))
    y = np.abs(x)
    rows.append(np.stack([x.max(axis=1), np.linalg.norm(np.maximum(y - 1, 0), axis=1), y.sum(axis=1) / math.sqrt(N),
                          np.linalg.norm(x, axis=1)]))
VALUES = np.concatenate(rows, axis=1)
assert np.allclose(VALUES.mean(axis=1), (3.24, 12.25, 25.23, 31.61), atol=0.03)
assert np.allclose(VALUES.std(axis=1), (0.351, 0.64, 0.603, 0.707), atol=0.015)
STEP = 0.25

ALT = ("Four narrow histograms on one axis from 0 to 35. The largest coordinate is near 3.2, the distance to the cube "
       "near 12.3, the scaled sum near 25.2, and the length near 31.6. Nearly all of each histogram lies in an "
       "interval four units wide.")


@figure("p8-cms-lipschitz", size=(FULL, 1.8), aspect="auto", alt=ALT)
def lipschitz(c):
    c.axes(0, 36, 0, 1.45, xlabel="", ylabel="", xticks=[5, 10, 15, 20, 25, 30, 35], yticks=[0.5, 1], over=0.03)
    names = (r"\max_i x_i", r"\text{distance to } [-1, 1]^n", r"\lVert x \rVert_1/\sqrt{n}", r"\lvert x \rvert")
    for v, name in zip(VALUES, names):
        edges = np.arange(math.floor(v.min() / STEP), math.ceil(v.max() / STEP) + 1) * STEP
        h, _ = np.histogram(v, bins=edges, density=True)
        pts = [(float(edges[0]), 0.0)]
        for x0, x1, y in zip(edges[:-1], edges[1:], h):
            pts += [(float(x0), float(y)), (float(x1), float(y))]
        pts.append((float(edges[-1]), 0.0))
        c.polygon(pts, fill=tint("accent", 0.65), color="accent", width=0.6)
        c.label((float(v.mean()), float(h.max())), name, pos="above", size="footnotesize")

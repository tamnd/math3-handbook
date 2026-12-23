"""P8, Chapter 6, fig:rmn-ellipse. Images of the unit circle under tall Gaussian matrices.

For m = 10 and m = 200 the program draws five m x 2 matrices A of independent N(0, 1) entries with a fixed seed. It
draws the image of the unit circle under the root of A^T A / m. The half axes are the singular values of A divided by
sqrt(m). The program checks this, and that for m = 200 all half axes are between 0.85 and 1.15.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(2)
ROOTS, AXES = {}, {}
for m in (10, 200):
    ROOTS[m], AXES[m] = [], []
    for _ in range(5):
        a = rng.standard_normal((m, 2))
        w, v = np.linalg.eigh(a.T @ a / m)
        root = v @ np.diag(np.sqrt(w)) @ v.T
        assert np.allclose(np.linalg.svd(a, compute_uv=False)[::-1] / math.sqrt(m), np.sqrt(w))
        ROOTS[m].append(root)
        AXES[m] += list(np.sqrt(w))
assert min(AXES[200]) > 0.85 and max(AXES[200]) < 1.15
assert max(AXES[10]) < 1.7

ALT = ("Two panels with five ellipses each and a dashed unit circle. (a) For m = 10 the ellipses have different "
       "shapes, some much longer or thinner than the circle. (b) For m = 200 all five are near the circle.")


@figure("p8-rmn-ellipse", size=(0.85 * FULL, 1.9), panels=2, alt=ALT)
def ellipse(a, b):
    for c, m in ((a, 10), (b, 200)):
        for root in ROOTS[m]:
            pts = [root @ (math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 121)]
            c.curve([(float(p[0]), float(p[1])) for p in pts], color="accent", width=0.8)
        c.circle((0, 0), 1, color="ink", width=1.1, dash="dashed")
        c.caption = f"$m = {m}$"

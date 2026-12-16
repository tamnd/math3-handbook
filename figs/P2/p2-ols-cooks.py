"""P2, Chapter 10, fig:ols-cooks (06-ols-diagnostics.md). Cook's distances of Anscombe's sets 1 and 3.

The distances D_i = r_i^2 h_ii / (p (1 - h_ii)) of def:ols-cooks-distance, with p = 2, drawn as stems at the index i
of the point in the data set of R. In set 1 the largest is 0.49, at point 3, which is (13, 7.58). In set 3 the point
(13, 12.74), number 3, has D = 1.39 and every other point has D < 0.31. The program checks these values and that D_i
equals the scaled distance between the fits with and without point i.
"""

import numpy as np
from olskit import ANSCOMBE, fit, line_design

from mhb.figlib import FULL, figure, style

D = {}
for k in (1, 3):
    x, y = ANSCOMBE[k]
    X = line_design(x)
    b, e, h, s2, d = fit(X, y)
    for i in range(11):
        keep = [j for j in range(11) if j != i]
        bi = np.linalg.lstsq(X[keep], np.asarray(y)[keep], rcond=None)[0]
        assert abs((X @ (b - bi)) @ (X @ (b - bi)) / (2 * s2) - d[i]) < 1e-9
    D[k] = d
assert abs(D[1].max() - 0.489) < 1e-3 and int(np.argmax(D[1])) == 2
assert abs(D[3][2] - 1.393) < 1e-3 and np.delete(D[3], 2).max() < 0.31

ALT = ("Two stem plots of Cook's distance against the index of the point, 1 to 11. (a) Set 1: all stems below 0.5. "
       "(b) Set 3: one stem, at index 3, rises to 1.39, and all others stay below 0.31.")


@figure("p2-ols-cooks", size=(FULL, 1.6), panels=2, share=True, aspect="auto", alt=ALT)
def cooks(a, b):
    for p, k in ((a, 1), (b, 3)):
        p.axes(0, 12, 0, 1.5, xlabel="i", ylabel=r"D_i", xticks=[1, 3, 5, 7, 9, 11], yticks=[0.5, 1.0, 1.5],
               over=0.6)
        for i, v in enumerate(D[k], start=1):
            p.segment((i, 0), (i, v), color="muted", width=style.VECTOR)
            p.point((i, v), color="accent", r=1.6)
        p.caption = f"set {k}"

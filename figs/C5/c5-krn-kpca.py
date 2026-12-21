"""C5, Chapter 11, fig:krn-kpca. The 300 simulated rings (seed 20261223) on their first two kernel principal
components, the scores sqrt(mu_j) u_j of the centred Gaussian Gram matrix. Left, width sigma = 1: the eigenvalues
41.64 and 34.55 carry 16.7 and 13.9 per cent of the trace, and the first component by itself separates the rings, with
scores from 0.036 to 0.588 on the inner ring and from -0.441 to -0.279 on the outer ring. Right, sigma = 3: the
first two eigenvalues 38.23 and 37.75 are nearly equal and the two components draw the rings again as two
circles, one around the other. The program checks these numbers."""

import numpy as np

from _kmc import mark
from _krn import gauss, kpca, ring_data
from mhb.figlib import FULL, figure

X, Y = ring_data()
J = np.eye(300) - 1 / 300
RES = {}
for s in (1.0, 3.0):
    K = gauss(X, X, s)
    mu, S = kpca(K, 2)
    RES[s] = (mu, S, np.trace(J @ K @ J))
mu, S, tr = RES[1.0]
assert [round(v, 2) for v in mu] == [41.64, 34.55] and [round(100 * v / tr, 1) for v in mu] == [16.7, 13.9]
assert [round(S[Y > 0, 0].min(), 3), round(S[Y > 0, 0].max(), 3)] == [0.036, 0.588]
assert [round(S[Y < 0, 0].min(), 3), round(S[Y < 0, 0].max(), 3)] == [-0.441, -0.279]
assert [round(v, 2) for v in RES[3.0][0]] == [38.23, 37.75]
assert max(np.abs(RES[s][1]).max() for s in RES) < 0.75

ALT = ("Two scatter plots of the ring points on new axes. Left: the inner ring points all have a positive first "
       "coordinate and the outer ring points all have a negative one, with a gap between them; the outer ring "
       "forms a thin loop on the left. Right: the outer ring forms a large circle and the inner ring a small "
       "circle inside it.")


@figure("c5-krn-kpca", size=(FULL, 2.6), panels=2, aspect="equal", alt=ALT)
def kpca_figure(a, b):
    for c, s in ((a, 1.0), (b, 3.0)):
        S = RES[s][1]
        c.axes(-0.75, 0.75, -0.75, 0.75, xlabel=r"\text{PC}_1", ylabel=r"\text{PC}_2", xticks=[-0.5, 0, 0.5],
               yticks=[-0.5, 0, 0.5], origin=(-0.75, -0.75), zero="", over=0.08)
        for p, y in zip(S, Y):
            mark(c, p, 0 if y > 0 else 1, r=1.0)
        c.caption = rf"$\sigma = {s:g}$"

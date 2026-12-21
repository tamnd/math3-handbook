"""C4, Chapter 9, fig:ipm-short-step. The short-step method on min x_1 + 2x_2 subject to x_1 + x_2 = 1, x >= 0,
drawn in the plane of the products (x_1 s_1, x_2 s_2) on logarithmic axes.

The start x = (1/2, 1/2), y = -1, s = (2, 3) is feasible with the products (1, 3/2), mu = 5/4 and
||XSe - mu e||/mu = 0.283 < 0.4. With n = 2 the neighbourhood N_2(0.4) is the cone |w_1 - w_2| <= 0.4 (w_1 + w_2)/sqrt 2
around the diagonal w_1 = w_2, which is the central path; on logarithmic axes it is the band 0.559 <= w_2/w_1 <=
1.79. The program runs _c4ipm.short_step with theta = 0.4 (sigma = 1 - 0.4/sqrt 2 = 0.717) to mu < 10^-3 and checks
that it takes 22 steps, that mu_k = sigma^k mu_0, and that every iterate is in the band; after one step the
proximity is below 0.1."""

import math

import numpy as np

from _c4ipm import proximity, short_step
from mhb.figlib import WIDE, figure

A = np.array([[1.0, 1.0]])
B = np.array([1.0])
C = np.array([1.0, 2.0])
RUN = short_step(A, B, C, np.array([0.5, 0.5]), np.array([-1.0]), np.array([2.0, 3.0]), 0.4, 1e-3)
SIGMA = 1 - 0.4 / math.sqrt(2)
assert len(RUN) - 1 == 22
assert abs(proximity(RUN[0][0], RUN[0][1]) - 0.283) < 1e-3
for k, (x, s, mu) in enumerate(RUN):
    assert abs(mu - 1.25 * SIGMA**k) < 1e-12 and proximity(x, s) <= 0.4
    assert np.all(x > 0) and np.all(s > 0)
assert all(proximity(x, s) < 0.1 for x, s, _ in RUN[1:])
W = [(math.log10(x[0] * s[0]), math.log10(x[1] * s[1])) for x, s, _ in RUN]
LO = (1 - 0.4 / math.sqrt(2)) / (1 + 0.4 / math.sqrt(2))
assert abs(LO - 0.559) < 1e-3

ALT = ("A plot of the products x_2 s_2 against x_1 s_1, both on logarithmic axes from 10^-3.5 to 1. The dashed "
       "diagonal is the central path, and a tinted band around it is the neighbourhood N_2(0.4). A chain of 23 dots "
       "starts at (1, 1.5), inside the band but away from the diagonal, falls close to the diagonal after one step, "
       "and then walks down along it in equal steps toward the origin.")


@figure("c4-ipm-short-step", size=(WIDE, 2.8), alt=ALT)
def short(c):
    lo, hi = -3.6, 0.35
    c.view(lo - 0.3, hi + 0.4, lo - 0.3, hi + 0.4)
    c.axes(lo, hi, lo, hi, xlabel="x_1 s_1", ylabel="x_2 s_2", origin=(lo, lo), zero="",
           xticks=[-3, -2, -1, 0], yticks=[-3, -2, -1, 0], over=0.15,
           xticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"])
    d = math.log10(1 / LO)
    band = [(lo, lo + d), (hi - d, hi), (hi, hi), (hi, hi - d), (lo + d, lo), (lo, lo)]
    c.region(band, color="accent", k=0.85)
    c.segment((lo, lo), (hi, hi), color="accent", dash="dashed", width=0.7)
    c.polyline(W, color="ink", width=0.5)
    for p in W:
        c.point(p, r=1.3)
    c.label(W[0], r"\text{start}", pos="above left", size="footnotesize", halo=True)
    c.label((-1.3, -1.75), r"N_2(0.4)", pos="below right", color="accent", size="footnotesize", halo=True)

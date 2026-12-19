"""C1, Chapter 7, fig:dls-growth. The growth factor of partial pivoting for random matrices and for Wilkinson's
matrix W_n.

For each n = 10, 20, ..., 100 the program draws 100 matrices with independent standard normal entries (numpy seed
7) and computes the growth factor with the same elimination as the Go function Growth. It checks that every growth
factor is below n, that the slope of log10(mean) against log10(n) is between 0.4 and 0.75, and that W_n has
growth exactly 2^(n-1) for n = 2, ..., 40."""

import math

import numpy as np

from _c1 import logaxes
from _dls import growth_np, wilkinson
from mhb.figlib import WIDE, figure

rng = np.random.default_rng(7)
NS = list(range(10, 101, 10))
G = {n: [growth_np(rng.standard_normal((n, n))) for _ in range(100)] for n in NS}
for n in NS:
    assert max(G[n]) < n, (n, max(G[n]))
MEAN = {n: sum(G[n]) / len(G[n]) for n in NS}
X = [math.log10(n) for n in NS]
Y = [math.log10(MEAN[n]) for n in NS]
mx, my = sum(X) / len(X), sum(Y) / len(Y)
SLOPE = sum((x - mx) * (y - my) for x, y in zip(X, Y)) / sum((x - mx) ** 2 for x in X)
assert 0.4 < SLOPE < 0.75, SLOPE
for n in range(2, 41):
    assert growth_np(wilkinson(n)) == 2.0 ** (n - 1)
ALT = ("A plot of the growth factor against n from 10 to 100, both on scales of powers of ten. For each n a column "
       "of 100 small dots lies between 1 and 9, and a line through their means rises gently from about 1.6 at "
       "n = 10 to about 5.4 at n = 100. An accent curve for Wilkinson's matrix rises steeply from 512 at n = 10 and leaves the top of "
       "the plot, at 10^10, near n = 34.")


@figure("c1-dls-growth", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def growth(c):
    logaxes(c, 0.95, 2.05, 0, 10, xlabel="n", ylabel=r"\rho_n", xticks=[1, 2], yticks=[0, 2, 4, 6, 8, 10],
            over=0.05)
    for n in NS:
        for g in G[n]:
            c.point((math.log10(n), math.log10(g)), r=0.6, color="muted")
    c.polyline([(x, y) for x, y in zip(X, Y)], color="ink", width=0.9)
    for x, y in zip(X, Y):
        c.point((x, y), r=1.4)
    wil = [(math.log10(n), (n - 1) * math.log10(2)) for n in range(10, 35)]
    c.curve(wil, color="accent")
    c.label(wil[8], "W_n", pos="left", color="accent", gap=3, halo=True)
    c.label((X[-1], Y[-1]), "mean", pos="above", math=False, size="footnotesize", gap=4, halo=True)

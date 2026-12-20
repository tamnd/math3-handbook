"""P3, Chapter 7, fig:lind-gaussian-vector. A correlated Gaussian pair and one of its projections.

The pair is X = (Z_1, 0.8 Z_1 + 0.6 Z_2) of ex:lind-correlated-pair, with 2000 values from numpy's default generator
with the seed 1. Panel (a) draws the first 1000 values, to keep the file small. It also draws the ellipses
<x, Sigma^{-1} x> = c with c = 2 log 2 and c = 2 log 20, which hold 50% and 95% of the law since <X, Sigma^{-1} X>
has the chi-squared law with 2 degrees of freedom, and the direction a = (1, 1)/sqrt 2. Panel (b) draws a histogram
of the 2000 projections <a, X> against the normal density with the variance <a, Sigma a> = 1.8. The program checks
the fractions of the sample inside the ellipses and the sample variance of the projections.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 2000
rng = np.random.default_rng(1)
Z = rng.standard_normal((N, 2))
X = np.column_stack([Z[:, 0], 0.8 * Z[:, 0] + 0.6 * Z[:, 1]])
SIGMA = np.array([[1.0, 0.8], [0.8, 1.0]])
Q = np.einsum("ij,jk,ik->i", X, np.linalg.inv(SIGMA), X)
LEVELS = (2 * math.log(2), 2 * math.log(20))
FRACS = [float(np.mean(Q <= c)) for c in LEVELS]
assert abs(FRACS[0] - 0.5) < 0.03 and abs(FRACS[1] - 0.95) < 0.015
A = np.array([1.0, 1.0]) / math.sqrt(2)
assert abs(A @ SIGMA @ A - 1.8) < 1e-12
P = X @ A
assert abs(float(np.var(P)) - 1.8) < 0.15
CHOL = np.linalg.cholesky(SIGMA)


def ellipse(c, m=181):
    u = np.linspace(0, 2 * math.pi, m)
    pts = math.sqrt(c) * CHOL @ np.vstack([np.cos(u), np.sin(u)])
    return [(float(x), float(y)) for x, y in pts.T]


W = 0.25
EDGES = np.arange(-4.5, 4.5 + W / 2, W)
COUNTS, _ = np.histogram(P, bins=EDGES)
HEIGHTS = COUNTS / (N * W)
VIEW = [(float(x), float(y)) for x, y in X[:1000] if abs(x) <= 3.5 and abs(y) <= 3.5]


def dens(x):
    return math.exp(-x * x / 3.6) / math.sqrt(3.6 * math.pi)


ALT = ("Two panels. (a) A cloud of 1000 points stretched along the diagonal y = x, with two ellipses along the same "
       "diagonal, the inner one around half of the points, and an arrow along the diagonal. (b) A histogram over -4.5 "
       "to 4.5 with one hump at 0, which follows a normal curve.")


@figure("p3-lind-gaussian-vector", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def gaussian_vector(a, b):
    a.axes(-3.5, 3.5, -3.5, 3.5, xlabel="x_1", ylabel="x_2", xticks=[-2, 2], yticks=[-2, 2], origin=(0, 0),
           xticklabels=["", "2"], zero="", over=0.2)
    a.label((-2, 0), "-2", pos="below", size="footnotesize", gap=2.6, halo=True)
    for p in VIEW:
        a.point(p, color="series1", r=0.45)
    for c in LEVELS:
        a.curve(ellipse(c), color="series2", width=1.0)
    a.arrow((0, 0), (2.4, 2.4), color="ink", label=r"a", pos="above left")
    a.caption = r"$1000$ values of $X$"
    b.axes(-4.5, 4.5, 0, 0.36, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.1, 0.2, 0.3],
           origin=(-4.5, 0), over=0.02)
    for x0, x1, h in zip(EDGES[:-1], EDGES[1:], HEIGHTS):
        box = [(float(x0), 0), (float(x0), float(h)), (float(x1), float(h)), (float(x1), 0)]
        b.region(box, color="series1")
        b.path(box, color="series1", width=0.4)
    b.function(dens, -4.5, 4.5, n=301, color="ink", width=0.8, dash="dashed")
    b.caption = r"the projections $\langle a, X \rangle$"

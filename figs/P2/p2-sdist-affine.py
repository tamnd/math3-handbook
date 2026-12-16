"""P2, Chapter 2, fig:sdist-affine (02-sdist-mvn.md). An affine image of a standard normal vector.

The method: with the seed 1, 1500 draws of Z ~ N_2(0, I); the right panel maps them by z -> mu + A z with
mu = (1, 2) and A = [[1.5, 0], [0.9, 0.6]], and maps the circle |z| = 2 to an ellipse. The program checks
A A^T = [[2.25, 1.35], [1.35, 1.17]] and that the sample covariance of the images is within 0.05 of it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Z = np.random.default_rng(1).normal(size=(1500, 2))
MU = np.array([1.0, 2.0])
A = np.array([[1.5, 0.0], [0.9, 0.6]])
X = Z @ A.T + MU
SIGMA = A @ A.T
assert np.allclose(SIGMA, [[2.25, 1.35], [1.35, 1.17]])
assert np.abs(np.cov(X.T) - SIGMA).max() < 0.05
T = np.linspace(0, 2 * math.pi, 145)
CIRCLE = np.column_stack([2 * np.cos(T), 2 * np.sin(T)])
assert np.abs(Z).max() < 4.5 and X[:, 0].min() > -4.5 and X[:, 0].max() < 7 and X[:, 1].min() > -3

ALT = ("Two clouds of 1500 points. Left: a round cloud around the origin with a circle of radius 2. Right: the same "
       "points stretched and sheared into a cloud tilted upward to the right, centred at (1, 2), with the circle "
       "mapped to a tilted ellipse.")


@figure("p2-sdist-affine", size=(FULL, 2.4), panels=2, share=False, aspect="equal", alt=ALT)
def affine(a, b):
    a.axes(-4.5, 4.5, -4.5, 4.5, xlabel="z_1", ylabel="z_2", xticks=[-4, -2, 2, 4], yticks=[-4, -2, 2, 4])
    for p in Z:
        a.point(p, color="series1", r=0.5)
    a.curve(list(CIRCLE), color="ink", width=0.8)
    a.caption = r"$\mathbf{Z}$"
    b.axes(-4.5, 7, -3, 6.5, xlabel="x_1", ylabel="x_2", xticks=[-4, -2, 2, 4, 6], yticks=[-2, 2, 4, 6])
    for p in X:
        b.point(p, color="series2", r=0.5)
    b.curve(list(CIRCLE @ A.T + MU), color="ink", width=0.8)
    b.point(MU, r=1.7)
    b.caption = r"$\boldsymbol{\mu} + A\mathbf{Z}$"

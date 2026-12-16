"""C1, Chapter 9, fig:evc-gauss-nodes. The Gauss-Legendre nodes as eigenvalues. For n = 2, ..., 12 the program
computes the eigenvalues of the n x n Jacobi matrix of the Legendre polynomials, with zero diagonal and off-diagonal
k / sqrt(4k^2 - 1), by the cyclic Jacobi method, and the weights 2 v_1^2 from the first components of the unit
eigenvectors (Golub-Welsch). The sweeps stop once off(J) <= 1e-15 ||J||_F, as in the Go code. It checks both against numpy's leggauss to 1e-13 and draws the nodes of each n as a
row of points in [-1, 1], with the size of each point growing with its weight."""

import math

import numpy as np

from _evc import jacobi_sweeps, legendre_jacobi
from mhb.figlib import WIDE, figure

ROWS = {}
for n in range(2, 13):
    J = legendre_jacobi(n)
    D, _ = jacobi_sweeps(J, 50, tol=1e-15)
    nodes = np.sort(np.diag(D))
    vals, vecs = np.linalg.eigh(J)
    weights = 2 * vecs[0] ** 2
    x, w = np.polynomial.legendre.leggauss(n)
    assert np.allclose(nodes, x, atol=1e-13) and np.allclose(weights, w, atol=1e-13), n
    ROWS[n] = list(zip(nodes, weights))

ALT = ("Eleven rows of points, one for each n from 2 at the bottom to 12 at the top, over the interval from -1 to "
       "1. Each row shows the n Gauss-Legendre nodes; the points are larger where the weight is larger, so the "
       "middle points are the largest. As n grows the nodes crowd toward the two ends of the interval and each row "
       "interlaces with the one below.")


@figure("c1-evc-gauss-nodes", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(-1.1, 1.1, 1.3, 12.7, xlabel="x", ylabel="n", xticks=[-1, -0.5, 0, 0.5, 1],
           yticks=[2, 4, 6, 8, 10, 12], xticklabels=["-1", "-0.5", "0", "0.5", "1"],
           yticklabels=["2", "4", "6", "8", "10", "12"], origin=(-1.1, 1.3), zero="", grid=False, over=0.05)
    for n, row in ROWS.items():
        c.segment((-1, n), (1, n), color="light", width=0.4)
        for x, w in row:
            c.point((x, n), r=0.8 + 2.2 * math.sqrt(w), color="accent")

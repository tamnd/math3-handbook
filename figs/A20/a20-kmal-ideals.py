"""A20, Chapter 2, fig:kmal-ideals. The chain of ideals 0 < CK < g'(A) < g(A) of an indecomposable affine matrix, for
A = (2, -2; -2, 2) with the realization of ex:kmal-realization-affine. The program computes the steps of the chain
that have finite dimension: the centre c = {h in h : <h, alpha_i> = 0 for all i} (prop:kmal-centre) has dimension
n - rank A = 1 and is spanned by K = alpha_1^vee + alpha_2^vee, which lies in h'; and g(A)/g'(A) has the dimension
dim h - dim h' = 1 (prop:kmal-derived). The middle step has infinite dimension, since every degree (k, k) is a root
(Chapter 5); the program does not compute it."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

import numpy as np  # noqa: E402

A = np.array([[2, -2], [-2, 2]])
COROOTS = np.array([[2, -2, 0], [-2, 2, 1]], dtype=float)
ROOTS = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
assert np.array_equal(COROOTS @ ROOTS.T, A)
n, rank = 2, np.linalg.matrix_rank(A)
DIM_H, DIM_HP = 2 * n - rank, np.linalg.matrix_rank(COROOTS)
_, s, vt = np.linalg.svd(ROOTS)
CENTRE = vt[len(s):]                                   # the h with <h, alpha_1> = <h, alpha_2> = 0
K = COROOTS.sum(axis=0)
assert DIM_H == 3 and DIM_HP == 2 and len(CENTRE) == n - rank == 1
assert np.allclose(np.cross(CENTRE[0], K), 0)
assert np.linalg.matrix_rank(np.vstack([COROOTS, K])) == DIM_HP          # K lies in h'
STEPS = [1, None, DIM_H - DIM_HP]                      # None: infinite

ALT = ("A chain of four symbols from left to right: 0, C K, g prime of A, and g of A, joined by arrows of inclusion. "
       "The arrows are marked plus 1, plus infinity and plus 1, the dimensions that each step adds.")

X = [0.0, 2.2, 4.8, 7.4]
NAMES = ["0", r"\mathbb{C}K", r"\mathfrak{g}'(A)", r"\mathfrak{g}(A)"]
GAP = [0.35, 0.55, 0.75, 0.75]


@figure("a20-kmal-ideals", size=(FULL, 0.9), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-0.6, 8.2, -0.45, 0.6)
    for x, name in zip(X, NAMES):
        c.label((x, 0), name, pos="center")
    for k, step in enumerate(STEPS):
        p, q = X[k] + GAP[k], X[k + 1] - GAP[k + 1]
        c.arrow((p, 0), (q, 0), color="accent", width=0.8)
        c.label(((p + q) / 2, 0.05), "+" + (str(step) if step else r"\infty"), pos="above", size="footnotesize")

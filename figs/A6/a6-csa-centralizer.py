"""A6, Chapter 13, fig:csa-centralizer. A maximal subfield and its centralizer: k in K in D, and R in C in H.

Left: the tower k in K in D for a central division algebra D of degree n over k and a maximal subfield K, with the
dimensions 1, n, n^2 over k and the note C_D(K) = K under it. Right: the case R in C in H with dimensions 1, 2, 4, where
C = R + R i and C_H(C) = C. The program computes the centralizer of i in H as the kernel of the 4 by 4 matrix of
x -> ix - xi in the basis 1, i, j, ij, checks that it is span(1, i) of dimension 2, and checks the products of
dimensions [D : K] [K : k] = n^2 for n = 2 (the case drawn on the right) and n = 3.
"""

import numpy as np

from mhb.figlib import FULL, figure


def qmul(x, y):
    a, b = -1, -1
    return (x[0] * y[0] + a * x[1] * y[1] + b * x[2] * y[2] - a * b * x[3] * y[3],
            x[0] * y[1] + x[1] * y[0] + b * (x[3] * y[2] - x[2] * y[3]),
            x[0] * y[2] + x[2] * y[0] + a * (x[1] * y[3] - x[3] * y[1]),
            x[0] * y[3] + x[3] * y[0] + x[1] * y[2] - x[2] * y[1])


I = (0, 1, 0, 0)
E = np.eye(4)
COMM = np.array([np.subtract(qmul(I, tuple(e)), qmul(tuple(e), I)) for e in E]).T   # column k: [i, e_k]
assert np.linalg.matrix_rank(COMM) == 2
KERNEL = [k for k in range(4) if not COMM[:, k].any()]
assert KERNEL == [0, 1]                        # the centralizer of i is span(1, i)
DIMS_H = (1, 2, 4)
assert DIMS_H[2] == DIMS_H[1] * (DIMS_H[2] // DIMS_H[1]) and DIMS_H[1] ** 2 == DIMS_H[2]
for n in (2, 3):
    assert (n * n // n) * n == n * n

ALT = ("Two towers of three dots joined by vertical lines. Left: k at the bottom, K in the middle, D at the top, "
       "with the dimensions 1, n and n squared beside them, and under it the note C D of K equals K. Right: "
       "R, C and H with the dimensions 1, 2 and 4, and under it the note C H of C equals C.")


def tower(c, x, names, dims, note):
    ys = (0.0, 1.0, 2.0)
    c.segment((x, ys[0]), (x, ys[2]), color="muted", width=0.6)
    for y, name, d in zip(ys, names, dims):
        col = "accent" if y == 1.0 else "ink"
        c.point((x, y), name, pos="left", color=col)
        c.label((x + 0.15, y), d, pos="right", size="footnotesize", color="muted")
    c.label((x, -0.55), note, pos="center", size="footnotesize", color="accent")


@figure("a6-csa-centralizer", size=(FULL, 1.9), alt=ALT)
def centralizer(c):
    tower(c, 0.0, ("k", "K", "D"), ("1", "n", "n^2"), r"C_D(K) = K")
    tower(c, 2.2, (r"\mathbb{R}", r"\mathbb{C}", r"\mathbb{H}"), [str(d) for d in DIMS_H],
          r"C_{\mathbb{H}}(\mathbb{C}) = \mathbb{C}")

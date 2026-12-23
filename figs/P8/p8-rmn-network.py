"""P8, Chapter 6, fig:rmn-network. A network with two groups, sorted by the second eigenvector.

The table has n = 400 people in two groups of 200, p = 0.3 and q = 0.1, with the people in random order and a fixed
seed. The program computes the eigenvalues of the table A, the norm of A - E A and the number of people that the second
eigenvector puts in the wrong group, and checks the numbers of the text. The panels show the part of the table for the
first 100 people, who are a random sample, because the order is random.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, P, Q, SHOW = 400, 0.3, 0.1, 100
rng = np.random.default_rng(0)
v = rng.permutation(np.repeat([1, -1], N // 2))
MEAN = np.where(np.equal.outer(v, v), P, Q)
A = np.triu(rng.random((N, N)) < MEAN).astype(float)
A = A + np.triu(A, 1).T
val, vec = np.linalg.eigh(A)
w = vec[:, -2] * np.sign(vec[:, -2] @ v)
WRONG = int(np.sum(np.sign(w) != v))
NOISE = np.linalg.norm(A - MEAN, 2)
assert np.allclose(np.linalg.eigvalsh(MEAN)[[0, -3, -2, -1]], [0, 0, 40, 80], atol=1e-9)
assert np.allclose(val[-3:], [15.2, 41.3, 81.3], atol=0.05) and math.isclose(NOISE, 15.3, abs_tol=0.05)
assert WRONG == 0

ALT = ("Three panels. (a) A square with dots without any pattern. (b) The same square after the sort: the lower left "
       "and the upper right quarter have about three times as many dots as the other two. (c) The sorted entries have "
       "two flat parts near the dashed lines at -1 and 1, with a jump between them at the middle of the axis.")


@figure("p8-rmn-network", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def network(a, b, c):
    first = np.arange(SHOW)
    for panel, order, words in ((a, first, "as we see it"), (b, first[np.argsort(w[:SHOW])], "after the sort")):
        i, j = np.nonzero(A[np.ix_(order, order)])
        panel.scatter([(x + 0.5, y + 0.5) for x, y in zip(i, j)], color="accent", r=0.45)
        panel.curve([(0, 0), (SHOW, 0), (SHOW, SHOW), (0, SHOW), (0, 0)], color="ink", width=0.6)
        panel.caption = words
    c.axes(0, N, -2.6, 2.6, xlabel="", ylabel="", xticks=[100, 300, 400], yticks=[-2, -1, 1, 2], over=0.1)
    for y in (-1, 1):
        c.segment((0, y), (N, y), color="muted", width=0.7, dash="dashed")
    c.curve([(k + 0.5, float(u)) for k, u in enumerate(np.sort(w) * math.sqrt(N))], color="accent", width=1.2)
    c.caption = r"sorted entries of $\sqrt n \, w$"

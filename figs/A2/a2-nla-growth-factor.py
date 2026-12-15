"""A2, Chapter 14, fig:nla-growth-factor. The growth factor of elimination with partial pivoting.

For n = 2, ..., 40 the program runs Gaussian elimination with partial pivoting on Wilkinson's matrix W_n (1 on the
diagonal and in the last column, -1 below the diagonal) and on 25 matrices of order n with independent N(0, 1)
entries, and records the growth factor rho = max |u_ij| / max |a_ij|. It plots log2 rho against n: W_n gives exactly
2^(n-1), the largest growth that partial pivoting allows, and the random matrices give a mean growth below 10 for every
n in the range.
"""

import random

from mhb.figlib import FULL, figure, style

NS = list(range(2, 41))


def growth(a):
    n = len(a)
    u = [r[:] for r in a]
    big0 = max(abs(x) for r in a for x in r)
    big = big0
    for k in range(n - 1):
        p = max(range(k, n), key=lambda i: abs(u[i][k]))      # the first of the largest, as in LAPACK
        u[k], u[p] = u[p], u[k]
        for i in range(k + 1, n):
            f = u[i][k] / u[k][k]
            for j in range(k, n):
                u[i][j] -= f * u[k][j]
        big = max(big, max(abs(x) for r in u for x in r))
    return big / big0


def wilkinson(n):
    return [[1.0 if i == j or j == n - 1 else (-1.0 if i > j else 0.0) for j in range(n)] for i in range(n)]


RNG = random.Random(1961)
W = [growth(wilkinson(n)) for n in NS]
R = []
for n in NS:
    g = [growth([[RNG.gauss(0, 1) for _ in range(n)] for _ in range(n)]) for _ in range(25)]
    R.append(sum(g) / len(g))
assert all(w == 2.0 ** (n - 1) for w, n in zip(W, NS, strict=True))
assert max(R) < 10 and all(r >= 1 for r in R)

ALT = ("A plot with n from 2 to 40 across and the growth factor up on a scale of powers of two from 1 to 2^40. A "
       "straight line of dots for Wilkinson's matrix climbs from 2 at n = 2 to 2^39 at n = 40. A second row of hollow "
       "circles for random matrices stays low, below 10, across the whole plot.")

L2 = [__import__("math").log2(x) for x in R]


@figure("a2-nla-growth-factor", size=(FULL, 2.2), aspect="auto", alt=ALT)
def growth_factor(c):
    c.axes(0, 42, 0, 41, xlabel="n", ylabel="", xticks=[10, 20, 30, 40], yticks=[10, 20, 30, 40],
           yticklabels=["2^{10}", "2^{20}", "2^{30}", "2^{40}"], origin=(0, 0), zero="", grid=True, over=0.5)
    for n, w in zip(NS, W, strict=True):
        c.point((n, n - 1), color="accent", r=1.5)
    for n, y in zip(NS, L2, strict=True):
        c.point((n, y), color="ink", hollow=True, r=1.4)
    c.text((30, 29), r"Wilkinson's $W_n$: $2^{n-1}$", pos="above left", size="footnotesize", color="accent")
    c.text((30, 3.5), "random matrices, mean of 25", pos="above", size="footnotesize")

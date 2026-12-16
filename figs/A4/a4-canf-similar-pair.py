"""A4, Chapter 10, fig:canf-similar-pair. N1 = J_2(0) + J_2(0) and N2 = J_2(0) + J_1(0) + J_1(0).

Both have chi = x^4 and m = x^2, but the Smith normal forms of xI - N1 and xI - N2 are diag(1, 1, x^2, x^2) and
diag(1, x, x, x^2). The method: the program checks N1^2 = N2^2 = 0 with N1, N2 not 0, and computes the block sizes from
the ranks of the powers (the number of blocks of size at least k is r_{k-1} - r_k). For a nilpotent matrix the
nontrivial invariant factors are x^e for the block sizes e, padded with 1 up to n entries, and the program builds the
diagonals from the block sizes in this way.
"""

import numpy as np

from mhb.figlib import FULL, figure


def jordan0(sizes):
    n = sum(sizes)
    m = np.zeros((n, n), dtype=int)
    at = 0
    for k in sizes:
        for i in range(k - 1):
            m[at + i, at + i + 1] = 1
        at += k
    return m


def block_sizes(N):
    n = len(N)
    r = [np.linalg.matrix_rank(np.linalg.matrix_power(N, k)) for k in range(n + 1)]
    at_least = [r[k - 1] - r[k] for k in range(1, n + 1)]
    return sorted((k for k in range(1, n + 1) for _ in range(at_least[k - 1] - (at_least[k] if k < n else 0))),
                  reverse=True)


def smith_diag(sizes, n):
    pows = sorted(sizes)
    return ["1"] * (n - len(pows)) + ["x" if e == 1 else f"x^{e}" for e in pows]


N1, N2 = jordan0([2, 2]), jordan0([2, 1, 1])
for N in (N1, N2):
    assert N.any() and not (N @ N).any()
assert block_sizes(N1) == [2, 2] and block_sizes(N2) == [2, 1, 1]
D1, D2 = smith_diag(block_sizes(N1), 4), smith_diag(block_sizes(N2), 4)
assert D1 == ["1", "1", "x^2", "x^2"] and D2 == ["1", "x", "x", "x^2"]

ALT = ("Two panels. Left: the 4 by 4 matrix N1 with two shaded 2 by 2 blocks, each with a 1 above the diagonal, and "
       "under it the Smith form diag(1, 1, x squared, x squared). Right: the 4 by 4 matrix N2 with a shaded 2 by 2 "
       "block and two shaded 1 by 1 blocks, and under it the Smith form diag(1, x, x, x squared).")

S = 0.42


def grid(c, m, blocks, diag, name):
    n = len(m)
    at = 0
    for k in blocks:
        a, b = at * S, (at + k) * S
        c.region([(a, -a), (b, -a), (b, -b), (a, -b)], color="accent", edge="accent")
        at += k
    c.polygon([(0, 0), (n * S, 0), (n * S, -n * S), (0, -n * S)], color="muted", width=0.4)
    for i in range(n):
        for j in range(n):
            v = m[i, j]
            c.label(((j + 0.5) * S, -(i + 0.5) * S), str(v), pos="center",
                    size="scriptsize" if v == 0 else "footnotesize", color="muted" if v == 0 else "ink", gap=0)
    c.label((n * S / 2, -n * S - 0.12), "xI - " + name + " \\approx \\operatorname{diag}(" + ", ".join(diag) + ")",
            pos="below", size="footnotesize", color="accent")


@figure("a4-canf-similar-pair", size=(FULL, 2.4), panels=2, alt=ALT)
def similar_pair(c1, c2):
    grid(c1, N1, [2, 2], D1, "N_1")
    c1.caption = r"$N_1 = J_2(0) \oplus J_2(0)$"
    grid(c2, N2, [2, 1, 1], D2, "N_2")
    c2.caption = r"$N_2 = J_2(0) \oplus J_1(0) \oplus J_1(0)$"

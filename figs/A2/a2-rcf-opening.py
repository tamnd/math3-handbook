"""A2, Chapter 7, fig:rcf-opening. The rational canonical forms of A = C(x^2 + 1) + C(x^2 + 1) and B = C(x^4 + 2x^2 + 1).

Two 4 x 4 grids. Each companion block is shaded, and the polynomial of the block is written at its right. The method: the
program builds each companion matrix from the coefficients of its polynomial, checks that A^2 = -I, and checks that
B satisfies (x^2 + 1)^2 but not x^2 + 1.
"""

import numpy as np

from mhb.figlib import FULL, figure


def companion(coeffs):
    """The companion matrix of x^d + a_{d-1} x^{d-1} + ... + a_0, from [a_0, ..., a_{d-1}]."""
    d = len(coeffs)
    c = np.zeros((d, d), dtype=int)
    for i in range(1, d):
        c[i, i - 1] = 1
    c[:, d - 1] = [-a for a in coeffs]
    return c


def block_sum(blocks):
    n = sum(len(b) for b in blocks)
    m = np.zeros((n, n), dtype=int)
    at = 0
    for b in blocks:
        k = len(b)
        m[at:at + k, at:at + k] = b
        at += k
    return m


A = block_sum([companion([1, 0]), companion([1, 0])])
B = companion([1, 0, 2, 0])
I4 = np.eye(4, dtype=int)
assert (A @ A == -I4).all()                                   # m_A = x^2 + 1
assert (B @ B != -I4).any()                                    # x^2 + 1 does not kill B
assert not (np.linalg.matrix_power(B, 4) + 2 * B @ B + I4).any()   # (x^2 + 1)^2 kills B

ALT = ("Two 4 by 4 grids of numbers. Left, A: two shaded 2 by 2 blocks on the diagonal, each labelled x squared "
       "plus 1 at its right, with entries 0, minus 1 in the first row and 1, 0 in the second. Right, B: one "
       "shaded 4 by 4 block labelled x to the 4 plus 2 x squared plus 1, with ones below the diagonal and last column minus 1, "
       "0, minus 2, 0.")

S = 0.42


def grid(c, m, blocks, names):
    n = len(m)
    at = 0
    for k, name in zip(blocks, names):
        a, b = at * S, (at + k) * S
        c.region([(a, -a), (b, -a), (b, -b), (a, -b)], color="accent", edge="accent")
        c.label((n * S, -(a + b) / 2), name, pos="right", color="accent", size="footnotesize", gap=6)
        at += k
    c.polygon([(0, 0), (n * S, 0), (n * S, -n * S), (0, -n * S)], color="muted", width=0.4)
    for i in range(n):
        for j in range(n):
            v = m[i, j]
            ctr = ((j + 0.5) * S, -(i + 0.5) * S)
            c.label(ctr, str(v), pos="center", size="scriptsize" if v == 0 else "footnotesize",
                    color="muted" if v == 0 else "ink")


@figure("a2-rcf-opening", size=(FULL, 2.4), panels=2, alt=ALT)
def opening(c1, c2):
    grid(c1, A, [2, 2], ["x^2 + 1", "x^2 + 1"])
    c1.caption = "$A$"
    grid(c2, B, [4], ["x^4 + 2x^2 + 1"])
    c2.caption = "$B$"

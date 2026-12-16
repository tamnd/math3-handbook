"""A4, Chapter 10, fig:canf-companion-blocks. Two block forms of B = I_2 + [[0, -1], [1, 0]].

The invariant factors of B are x - 1 and x^3 - x^2 + x - 1 = (x - 1)(x^2 + 1), and its elementary divisors are
x - 1, x - 1 and x^2 + 1. Left: the rational canonical form C(x - 1) + C(x^3 - x^2 + x - 1). Right: the elementary
divisor form C(x - 1) + C(x - 1) + C(x^2 + 1). The method: the program builds the companion matrices from the
coefficients, checks that B and both forms have the characteristic polynomial (x - 1)^2 (x^2 + 1), that
x^3 - x^2 + x - 1 kills all three while (x - 1)(x^2 + 1) has no proper monic divisor that does, and that the
ranks of M - I, (M - I)^2, M^2 + I and (M^2 + I)^2 agree for the three matrices.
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


B = block_sum([np.eye(2, dtype=int), np.array([[0, -1], [1, 0]])])
R = block_sum([companion([-1]), companion([-1, 1, -1])])
E = block_sum([companion([-1]), companion([-1]), companion([1, 0])])
assert R.tolist() == [[1, 0, 0, 0], [0, 0, 0, 1], [0, 1, 0, -1], [0, 0, 1, 1]]
I4 = np.eye(4, dtype=int)


def ranks(M):
    """The ranks of M - I, (M - I)^2, M^2 + I and (M^2 + I)^2."""
    return [np.linalg.matrix_rank(np.linalg.matrix_power(Q, k)) for Q in (M - I4, M @ M + I4) for k in (1, 2)]


for M in (B, R, E):
    assert [round(a) for a in np.poly(M)] == [1, -2, 2, -2, 1]          # (x - 1)^2 (x^2 + 1)
    assert not (M @ M @ M - M @ M + M - I4).any()                       # x^3 - x^2 + x - 1 kills M
    assert (M - I4).any() and (M @ M + I4).any()                        # the proper divisors do not
    assert ranks(M) == ranks(B) == [2, 2, 2, 2]

ALT = ("Two 4 by 4 grids of numbers. Left: a shaded 1 by 1 block 1 labelled x minus 1, and a shaded 3 by 3 block "
       "labelled x cubed minus x squared plus x minus 1, with ones below its diagonal and the last column 1, minus 1, "
       "1. Right: two shaded 1 by 1 blocks 1, each labelled x minus 1, and a shaded 2 by 2 block labelled x squared "
       "plus 1, with rows 0, minus 1 and 1, 0.")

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
            c.label(((j + 0.5) * S, -(i + 0.5) * S), str(v), pos="center",
                    size="scriptsize" if v == 0 else "footnotesize", color="muted" if v == 0 else "ink", gap=0)


@figure("a4-canf-companion-blocks", size=(FULL, 2.2), panels=2, alt=ALT)
def companion_blocks(c1, c2):
    grid(c1, R, [1, 3], ["x - 1", "x^3 - x^2 + x - 1"])
    c1.caption = r"$\text{invariant factors}$"
    grid(c2, E, [1, 1, 2], ["x - 1", "x - 1", "x^2 + 1"])
    c2.caption = r"$\text{elementary divisors}$"

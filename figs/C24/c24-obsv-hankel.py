"""C24, Chapter 3, fig:obsv-hankel. The singular values of the block Hankel matrix H_{10,10}, without and with noise.

The data are h_k = 2 (0.8)^(k-1) - (0.5)^(k-1) + 0.5 (-0.6)^(k-1) for k = 1, ..., 19, the Markov parameters of a system
of dimension 3. The noisy data add 0.001 e_k, where e_1, ..., e_19 are standard normal numbers from
numpy.random.default_rng(1), so the seed is 1. The program checks that the exact matrix has the rank 3 with fractions,
and it plots log10 of the singular values.
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import figure

K = 10
SEED = 1
SIGMA = 1e-3
k = np.arange(1, 2 * K)
H_EXACT = 2 * 0.8 ** (k - 1) - 0.5 ** (k - 1) + 0.5 * (-0.6) ** (k - 1)
NOISE = np.random.default_rng(SEED).standard_normal(2 * K - 1)
H_NOISY = H_EXACT + SIGMA * NOISE


def hankel(g):
    return np.array([[g[i + j] for j in range(K)] for i in range(K)])


def exact_rank():
    """The rank of H_{10,10} for the exact data, by row reduction with fractions."""
    g = [2 * Fraction(4, 5) ** j - Fraction(1, 2) ** j + Fraction(1, 2) * Fraction(-3, 5) ** j for j in range(2 * K - 1)]
    a = [[g[i + j] for j in range(K)] for i in range(K)]
    r = 0
    for c in range(K):
        p = next((i for i in range(r, K) if a[i][c] != 0), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        for i in range(r + 1, K):
            f = a[i][c] / a[r][c]
            a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


assert exact_rank() == 3
SV_EXACT = np.linalg.svd(hankel(H_EXACT), compute_uv=False)
SV_NOISY = np.linalg.svd(hankel(H_NOISY), compute_uv=False)
assert SV_EXACT[3] < 1e-12 and SV_EXACT[2] > 0.3
assert SV_NOISY[2] > 0.29 and 1e-4 < SV_NOISY[3] < 3e-3 and SV_NOISY[-1] > 1e-4
assert abs(SV_EXACT[0] - 4.612) < 1e-3

ALT = ("A graph with the index i from 1 to 10 on the horizontal axis and the singular value on a logarithmic vertical "
       "axis from 10^-4 to 10. For the exact data three hollow dots lie at about 4.6, 0.63 and 0.30, and the other "
       "singular values are 0. For the data with noise the first three filled dots lie at the same heights, and the "
       "other seven lie between about 0.0006 and 0.003. A wide gap separates the third dot from the fourth.")


@figure("c24-obsv-hankel", size=(3.4, 2.3), aspect="auto", alt=ALT)
def hankel_fig(a):
    a.view(-0.6, 11.2, -4.7, 1.6)
    a.axes(0, 10.4, -4, 1, xlabel="i", ylabel=r"\sigma_i", xticks=list(range(1, 11)), yticks=[-4, -3, -2, -1, 0, 1],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1", "10"], origin=(0, -4), over=0.3)
    for i in range(3):
        a.point((i + 1, np.log10(SV_EXACT[i])), color="series1", hollow=True, r=3.2)
    for i, s in enumerate(SV_NOISY):
        a.point((i + 1, np.log10(s)), color="series2")
    a.text((4.2, np.log10(SV_NOISY[3])), "noise", pos="above right", color="series2")
    a.text((3.2, np.log10(SV_EXACT[2])), "exact", pos="right", color="series1")

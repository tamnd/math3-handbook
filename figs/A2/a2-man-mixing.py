"""A2, Chapter 13, fig:man-mixing. A Markov chain approaches its steady state at the rate of its second eigenvalue.

The lazy random walk on a cycle of n states stays put with probability 1/2 and moves to each neighbour with
probability 1/4. Its matrix P is stochastic and primitive, its steady state q is uniform, and its eigenvalues are
(1 + cos(2 pi j / n)) / 2, so the second largest in size is gamma_n = (1 + cos(2 pi / n)) / 2: 0.854 for n = 8 and
0.962 for n = 16. The program starts at state 1 and plots log10 of |P^k e_1 - q|_1 for k = 0, 5, ..., 160 as dots, with the
dashed lines 1.2 gamma_n^k. The dots follow the lines, and the cycle of 16 states needs about four times as many
steps as the cycle of 8 for the same accuracy. The program checks the ratio d_{k+1} / d_k against gamma_n.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

K = 160
DIST, GAMMA = {}, {}
for n in (8, 16):
    s = np.roll(np.eye(n), 1, axis=0)
    p = (np.eye(n) + (s + s.T) / 2) / 2
    assert np.allclose(p.sum(axis=0), 1)
    g = (1 + np.cos(2 * np.pi / n)) / 2
    lam = sorted(abs(np.linalg.eigvalsh(p)))[::-1]
    assert abs(lam[0] - 1) < 1e-12 and abs(lam[1] - g) < 1e-12
    x, q, d = np.eye(n)[0], np.ones(n) / n, []
    for _ in range(K + 1):
        d.append(np.abs(x - q).sum())
        x = p @ x
    assert abs(d[K] / d[K - 1] - g) < 1e-5 and 1.15 < d[K] / g ** K < 1.3
    DIST[n], GAMMA[n] = d, g
assert abs(GAMMA[8] - 0.854) < 1e-3 and abs(GAMMA[16] - 0.962) < 1e-3

ALT = ("A plot with the step k from 0 to 160 across and powers of ten from 10^-12 to 1 up. Two rows of dots start near 2 "
       "and fall along straight dashed lines: the dots for 8 states fall steeply to about 10^-11 at k = 160, and "
       "the dots for 16 states fall slowly to about 2.5 times 10^-3.")


@figure("a2-man-mixing", size=(FULL, 2.4), aspect="auto", alt=ALT)
def mixing(c):
    c.axes(0, K, -12.5, 0.8, xlabel="k", ylabel="", xticks=[0, 40, 80, 120, 160],
           yticks=[-12, -9, -6, -3, 0], yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"],
           origin=(0, -12.5), zero="", grid=True, over=0.3)
    for n, k0 in ((8, 70), (16, 110)):
        g = GAMMA[n]
        c.segment((0, np.log10(1.2)), (K, np.log10(1.2 * g ** K)), color="muted", width=style.VECTOR,
                  dash="dashed")
        for k in range(0, K + 1, 5):
            c.point((k, np.log10(DIST[n][k])), color="accent", r=1.5)
        c.label((k0, np.log10(DIST[n][k0])), f"n = {n}", pos="above right", size="footnotesize")

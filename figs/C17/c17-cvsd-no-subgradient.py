"""C17, Chapter 3, fig:cvsd-no-subgradient. A finite convex function on l^2 with no subgradient at a point.

f(x) = sum n x_n^2 on l^2 and x_n = n^(-1.4). (a) The coordinates x_n and the coordinates 2 n x_n = 2 n^(-0.4) of the
only candidate for a subgradient, for n = 1, ..., 12. (b) For the cut point z with z_n = x_n for n <= N and 0 after,
the distance ||z - x|| (a tail of sum n^(-2.8)) and the norm of the subgradient y^(N) at z (a partial sum of
4 n^(-0.8)), on logarithmic scales for N = 1, ..., 10^4. The tails add an integral estimate after n = 10^6.
"""

import numpy as np

from mhb.figlib import FULL, figure

M = 10 ** 6
NS = np.arange(1, M + 1, dtype=float)
T28 = NS ** -2.8
P08 = 4 * NS ** -0.8
TAIL28 = M ** -1.8 / 1.8                                # integral of t^(-2.8) from M to infinity
REST28 = np.cumsum(T28[::-1])[::-1] + TAIL28            # REST28[k] = sum over n >= k + 1
PART08 = np.cumsum(P08)


def dist(N):
    """||z^(N) - x||: the square root of the sum over n > N of n^(-2.8)."""
    return float(np.sqrt(REST28[N]))


def ynorm(N):
    """||y^(N)||: the square root of the sum over n <= N of 4 n^(-0.8)."""
    return float(np.sqrt(PART08[N - 1]))


assert abs(REST28[0] - np.sum(T28) - TAIL28) < 1e-9
for N in (1, 10, 100, 1000):
    assert dist(N) > dist(N * 10) and ynorm(N) < ynorm(N * 10)
    assert dist(N) ** 2 <= 1.25 * N ** -0.8                         # ||z - x||^2 <= eps_N <= 1.25 N^(-0.8)
assert ynorm(1) == 2.0 and ynorm(10 ** 4) > 10                      # the norm grows like N^(0.1)

NN = np.unique(np.round(np.logspace(0, 4, 41)).astype(int))
LOGD = [(np.log10(N), np.log10(dist(N))) for N in NN]
LOGY = [(np.log10(N), np.log10(ynorm(N))) for N in NN]
assert LOGD[0][1] < 0 < LOGY[0][1] and LOGD[-1][1] < -3.5 and LOGY[-1][1] > 1

ALT = ("Two panels. (a) Two rows of dots over n from 1 to 12: the lower dots fall fast toward zero, the upper dots "
       "start at 2 and fall slowly. (b) On logarithmic scales over N from 1 to 10 000, one curve falls from about "
       "0.5 to below 0.001, and the other curve rises slowly from 2 to above 10.")


@figure("c17-cvsd-no-subgradient", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def no_subgradient(a, b):
    a.view(-0.9, 13.6, -0.35, 2.55)
    a.axes(0, 12.8, 0, 2.2, xlabel="n", ylabel="", xticks=[1, 4, 8, 12], yticks=[1, 2], over=0.3)
    for n in range(1, 13):
        a.point((n, n ** -1.4), r=1.4)
        a.point((n, 2 * n ** -0.4), r=1.4, color="accent")
    a.label((5.0, 2 * 5.0 ** -0.4), r"2 n x_n", pos="above right", color="accent")
    a.label((3.0, 3.0 ** -1.4), r"x_n", pos="above right")
    a.caption = r"$x_n = n^{-1.4}$ and $2 n x_n$"
    b.view(-0.6, 4.75, -4.35, 1.75)
    b.axes(0, 4.3, -4.0, 1.3, xlabel="N", ylabel="", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "10^2", "10^3", "10^4"], yticks=[-3, -2, -1, 1],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "10"], over=0.3, zero="")
    b.curve(LOGD, color="ink")
    b.curve(LOGY, color="accent")
    b.label((2.0, np.log10(dist(100))), r"\lVert z - x \rVert", pos="above right")
    b.label((2.0, np.log10(ynorm(100))), r"\lVert y^{(N)} \rVert", pos="below right", color="accent")
    b.caption = r"$\lVert z - x \rVert \to 0$ and $\lVert y^{(N)} \rVert \to \infty$"

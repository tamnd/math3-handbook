"""N8, Chapter 2, fig:fejr-divergence. The partial sums at 0 of Fejer's continuous function with a divergent series.

f = sum_q B_q / q^2 with B_q = B_{m_q, n_q}, n_q = 2^(q^3), m_q = 2 n_q (thm:fejr-divergent). At 0, S_N B_{m,n}(0) is
the sum of 1/k over the k <= n with m - k <= N, minus the sum of 1/k over the k <= n with m + k <= N. So the block q
gives a spike over 2^(q^3) <= N <= 3 2^(q^3), that is log2 N in [q^3, q^3 + log2 3], with the peak H(n_q)/q^2 at
N = m_q. The peaks are 1.5, 1.53, 2.14 and 2.81 for q <= 4, and each is at least q log 2. H(n) is summed exactly for
n < 10^6 and by H(n) = log n + gamma + 1/(2n) - 1/(12 n^2) beyond.
"""

import math

from mhb.figlib import FULL, figure

GAMMA = 0.5772156649015329
_H = [0.0]
for _k in range(1, 10 ** 6):
    _H.append(_H[-1] + 1 / _k)


def H(n):
    n = int(n)
    if n < 10 ** 6:
        return _H[max(n, 0)]
    return math.log(n) + GAMMA + 1 / (2 * n) - 1 / (12 * n * n)


def block(q, N):
    n = 2 ** (q ** 3)
    m = 2 * n
    lo = max(1, m - N)
    first = H(n) - H(lo - 1) if lo <= n else 0.0
    second = H(min(n, N - m)) if N > m else 0.0
    return (first - second) / q ** 2


def Sf0(N):
    return sum(block(q, N) for q in range(1, 6))


PEAK = {q: H(2 ** (q ** 3)) / q ** 2 for q in range(1, 9)}
assert [round(PEAK[1], 1), round(PEAK[2], 2), round(PEAK[3], 2), round(PEAK[4], 2)] == [1.5, 1.53, 2.14, 2.81]
assert all(PEAK[q] >= q * math.log(2) for q in range(1, 9))
for q in range(1, 5):
    n = 2 ** (q ** 3)
    assert abs(Sf0(2 * n) - PEAK[q]) < 1e-9 and abs(Sf0(n - 1)) < 1e-9 and abs(Sf0(3 * n)) < 1e-9
assert abs(block(1, 4) - (1 + 1 / 2)) < 1e-15        # S_4 B_{4,2}(0) = 1 + 1/2

XS = sorted(set([i / 40 for i in range(0, 66 * 40 + 1)] + [q ** 3 + j / 400 * math.log2(3) for q in range(1, 5)
                                                           for j in range(401)]))
PTS = [(x, Sf0(int(round(2 ** x)) if x < 50 else int(2 ** x))) for x in XS]

ALT = ("Two panels. Left: the partial sums of Fejer's function at 0 against log2 N from 0 to 66. The graph is 0 "
       "except for four spikes near log2 N = 1, 8, 27 and 64, of heights 1.5, 1.53, 2.14 and 2.81. Right: dots for "
       "the peaks for q = 1 to 8, which grow slowly, above the line q log 2.")


@figure("n8-fejr-divergence", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT,
        ratios=(1.5, 1))
def divergence(left, right):
    left.axes(0, 67, 0, 3.2, xlabel=r"\log_2 N", ylabel="", xticks=[1, 8, 27, 64], yticks=[1, 2, 3], over=2)
    left.curve(PTS, color="series1", width=0.8)
    for q in range(1, 5):
        left.label((q ** 3 + 1, PEAK[q]), f"{PEAK[q]:.2f}".rstrip("0"), pos="above", size="scriptsize", gap=2)
    left.caption = "$S_N f(0)$"
    right.axes(0, 8.6, 0, 6.2, xlabel="q", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[2, 4, 6], over=0.4)
    right.segment((0, 0), (8.4, 8.4 * math.log(2)), color="series2", width=0.8, dash="dashed")
    for q in range(1, 9):
        right.point((q, PEAK[q]), r=1.4, color="series1")
    right.label((6.5, 6.5 * math.log(2)), r"q \log 2", pos="below right", size="scriptsize", color="series2", gap=2)
    right.caption = r"the peaks $S_{m_q} f(0)$"

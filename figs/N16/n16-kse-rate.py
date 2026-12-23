"""N16, Chapter 8, fig:kse-rate. The entropy of n symbols of a Markov shift divided by n, and the conditional entropy.

The entropies are sums over all words of length n at most 12. The program asserts 0.6500 and 1.2075 bits for one and
two symbols, and that all differences from n = 2 on are 0.5575 bits.
"""

import math

from mhb.figlib import FULL, figure

P = ((0.9, 0.1), (0.5, 0.5))
LAW = (5 / 6, 1 / 6)


def word_entropy(n):
    words = list(enumerate(LAW))
    for _ in range(n - 1):
        words = [(j, m * P[i][j]) for i, m in words for j in (0, 1)]
    return -sum(m * math.log2(m) for _, m in words)


N = 12
A = [0.0] + [word_entropy(n) for n in range(1, N + 1)]
MEAN = [(n, A[n] / n) for n in range(1, N + 1)]
STEP = [(n, A[n] - A[n - 1]) for n in range(1, N + 1)]
RATE = STEP[1][1]
assert abs(A[1] - 0.6500) < 5e-5 and abs(A[2] - 1.2075) < 5e-5 and abs(RATE - 0.5575) < 5e-5
assert all(abs(y - RATE) < 1e-12 for _, y in STEP[1:])
assert all(y > z for (_, y), (_, z) in zip(MEAN, MEAN[1:]))

ALT = ("Dots against n from 1 to 12. Both rows start at 0.65. The upper row comes down slowly to 0.565. The lower row "
       "is on a level line at 0.5575 from n = 2 on.")


@figure("n16-kse-rate", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def rate(c):
    c.axes(0, 13, 0.53, 0.665, xlabel="n", ylabel="", xticks=[1, 2, 4, 6, 8, 10, 12], yticks=[0.5575, 0.6, 0.65],
           yticklabels=["0.5575", "0.60", "0.65"], origin=(0, 0.53), over=0.0)
    c.segment((0, RATE), (12.6, RATE), color="muted", width=0.7, dash="dashed")
    c.polyline(MEAN, color="accent", width=0.6)
    for p in MEAN[1:]:
        c.point(p, color="accent", r=2.0)
    for p in STEP[1:]:
        c.point(p, color="ink", hollow=True, r=2.0)
    c.point(MEAN[0], color="accent", r=2.0)
    c.label((4, MEAN[3][1]), r"\tfrac1n H(\xi_0^{n-1})", pos="above right", size="footnotesize", color="accent")
    c.label((6.5, RATE), r"H(\xi \mid \xi_1^{n-1})", pos="below", size="footnotesize", gap=5)

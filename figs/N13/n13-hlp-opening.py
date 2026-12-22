"""N13, Chapter 5, fig:hlp-opening. The sums of 16 exponentials with lacunary frequencies and with frequencies in a row.

Left: |f| for the sum of exp(2 pi i 2^j x), j = 1, ..., 16, as the maximum over 256 short intervals. Right: |g| for the
sum of exp(2 pi i j x). Both have the norm 4 in L^2. The program finds the fourth powers of the norms in L^4 as means over
a grid that is finer than the largest frequency of the square, so that the means are the exact integrals, and checks that the
ratios are 2 - 1/16 and (2 * 16 + 1/16) / 3.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, n = 16, 2 ** 19


def size(freqs):
    c = np.zeros(n)
    c[freqs] = n
    return np.abs(np.fft.ifft(c))


F = size([2 ** j for j in range(1, N + 1)])
G = size(list(range(1, N + 1)))
for A, ratio in ((F, 1.9375), (G, 10.6875)):
    assert abs(np.mean(A ** 2) - N) < 1e-9
    assert abs(np.mean(A ** 4) / N ** 2 - ratio) < 1e-9
assert 2 - 1 / N == 1.9375 and (2 * N + 1 / N) / 3 == 10.6875
M = 256
TOP = F.reshape(M, n // M).max(axis=1)
assert abs(TOP[0] - N) < 1e-9

ALT = ("Two panels over the interval [0, 1] with the heights 0 to 16. Left: a ragged curve that starts at 16, falls at once "
       "to about 8 and stays between 5 and 12 with many small peaks. Right: a smooth curve that is 16 at both ends, falls to 0 at "
       "1/16 and then has only low bumps. A dashed line marks the height 4.")


@figure("n13-hlp-opening", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    for c in (left, right):
        c.axes(0, 1, 0, 16, xlabel="x", ylabel="", xticks=[0, 0.5, 1], xticklabels=["0", r"\frac12", "1"],
               yticks=[4, 8, 12, 16], zero="", over=0.04)
        c.path([(0, 4), (1, 4)], color="muted", width=0.8, dash="dashed")
    left.path([((i + 0.5) / M, float(v)) for i, v in enumerate(TOP)], color="accent", width=0.7)
    right.path([(i / 1024, float(G[i * (n // 1024) % n])) for i in range(1025)], color="accent", width=1.0)
    left.caption = r"frequencies $2^j$"
    right.caption = r"frequencies $j$"

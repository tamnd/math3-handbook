"""P7, Chapter 5, fig:mzes-linearization. The mean score of 40 values from a Cauchy law with the center 0, as a function of
the center, and the line through its value at 0 with the slope -V = -1/2. The program finds the zeros of both.
"""

import numpy as np

from mhb.figlib import WIDE, figure

N = 40
X = np.random.default_rng(12).standard_cauchy(N)


def score(t):
    u = X - t
    return float(np.mean(2 * u / (1 + u * u)))


HEIGHT = score(0.0)
LINE_ZERO = 2 * HEIGHT
lo, hi = -1.0, 1.0
assert score(lo) > 0 > score(hi)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if score(mid) > 0 else (lo, mid)
ZERO = lo
print(f"height {HEIGHT:.4f}, zero of the line {LINE_ZERO:.4f}, zero {ZERO:.4f}")

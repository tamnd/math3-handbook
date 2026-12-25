"""N16, Chapter 8, fig:kse-returns. The numbers (log2 R_n)/n for a random sequence of a Markov shift.

The sequence has 10^6 symbols (seed 1). R_n is the first return of the word of n symbols at a starting place. The
program draws the starting places 0, 1000, 2000, 3000, 4000 and the mean over the 5000 places 0, 100, 200, ..., for n from 1 to 16. It asserts that the mean at
n = 16 is within 0.06 bits of the entropy 0.5575, and that no more than 2 percent of the places have no return.
"""

import math
import random

from mhb.figlib import FULL, figure

P = (0.1, 0.5)
RATE = 5 / 6 * -(0.9 * math.log2(0.9) + 0.1 * math.log2(0.1)) + 1 / 6
N, STARTS, LAST = 10 ** 6, 5000, 16
RNG = random.Random(1)
s, SYMBOLS = 0, bytearray()
for _ in range(N):
    s = 1 if RNG.random() < P[s] else 0
    SYMBOLS.append(s)
SYMBOLS = bytes(SYMBOLS)


def rate(i, n):
    """(log2 R_n)/n at the place i, or None without a return."""
    j = SYMBOLS.find(SYMBOLS[i:i + n], i + 1)
    return None if j < 0 else math.log2(j - i) / n


MEAN = []
for n in range(1, LAST + 1):
    vals = [rate(100 * k, n) for k in range(STARTS)]
    good = [v for v in vals if v is not None]
    assert len(good) >= 0.98 * STARTS, (n, len(good))
    MEAN.append((n, sum(good) / len(good)))
assert abs(RATE - 0.5575) < 5e-5 and abs(MEAN[-1][1] - RATE) < 0.06, MEAN
PATHS = [[(n, rate(i, n)) for n in range(1, LAST + 1)] for i in (0, 1000, 2000, 3000, 4000)]
assert all(v is not None and v <= 2.6 for p in PATHS for _, v in p), PATHS

ALT = ("Five thin curves against n from 1 to 16, a level line at 0.5575, and a thick curve of the mean that rises "
       "from below and stays a little below the line. One thin curve falls from 2.6 to 0.5. Three are 0 at first and "
       "jump up at n = 8, 9 and 15. One is 0 for all n.")


@figure("n16-kse-returns", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def returns(c):
    c.axes(0, 16.8, -0.15, 2.7, xlabel="n", ylabel=r"\tfrac1n \log_2 R_n", xticks=[3, 6, 9, 12, 15],
           origin=(0, -0.15), zero="", yticks=[0, 0.5, 1, 1.5, 2, 2.5], yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"], over=0.0)
    for p in PATHS:
        c.polyline(p, color="muted", width=0.5)
    c.segment((0, RATE), (LAST, RATE), color="ink", width=0.8, dash="dashed")
    c.polyline(MEAN, color="accent", width=1.5)
    c.label((LAST, RATE), "0.5575", pos="right", size="scriptsize", gap=3)

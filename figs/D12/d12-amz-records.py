"""D12, Chapter 1, fig:amz-records. The mean number of records in 10,000 random permutations against H_n.

A record of a sequence is an entry larger than every entry before it. The program draws 10,000 random permutations of
50 elements with a fixed seed and counts the records of each prefix of length n; the order of a prefix is a random
permutation of n elements. The dots are the mean counts for n = 1, ..., 50, and the curve is the harmonic number H_n
(Theorem amz-records). The program checks that each mean is within 0.05 of H_n.
"""

import random

from mhb.figlib import FULL, figure

N, T = 50, 10000
rng = random.Random(12)
TOTAL = [0] * (N + 1)
for _ in range(T):
    p = list(range(N))
    rng.shuffle(p)
    best, rec = -1, 0
    for n, v in enumerate(p, start=1):
        if v > best:
            best, rec = v, rec + 1
        TOTAL[n] += rec
MEAN = [TOTAL[n] / T for n in range(1, N + 1)]
H = [sum(1 / k for k in range(1, n + 1)) for n in range(1, N + 1)]
assert MEAN[0] == 1.0 and all(abs(m - h) < 0.05 for m, h in zip(MEAN, H))
assert abs(H[-1] - 4.499) < 0.001

ALT = ("Dots for the mean number of records over 10,000 random permutations, for n from 1 to 50, and a curve for the "
       "harmonic number H_n. The curve rises fast at first and then slowly, like the logarithm, to about 4.5 at "
       "n = 50. The dots lie on the curve.")


@figure("d12-amz-records", size=(FULL * 0.8, 2.0), alt=ALT, aspect="auto")
def records(c):
    c.axes(0, 52, 0, 5, xlabel="n", ylabel="", xticks=[1, 10, 20, 30, 40, 50], yticks=[1, 2, 3, 4, 5], over=0.3)
    c.path([(n, h) for n, h in enumerate(H, start=1)], color="series1", width=1.0)
    for n, m in enumerate(MEAN, start=1):
        c.point((n, m), color="series2", r=1.3)
    c.label((50, H[-1]), "H_n", pos="above", color="series1")
    c.text((30, 1.6), "mean records in 10,000 permutations", pos="center", size="scriptsize", color="series2")

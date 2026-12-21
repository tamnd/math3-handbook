"""A8, Chapter 10, fig:fsi-involutions. In S_n the number of square roots of 1 is the sum of the degrees.

The program counts the permutations sigma of n points with sigma^2 = 1 by brute force for n <= 7, and by the
recurrence a_n = a_{n-1} + (n - 1) a_{n-2} for n <= 10. It computes f^lambda for every partition lambda of n by the
hook length formula, and checks that sum_lambda f^lambda = a_n for n = 1, ..., 10, and that sum (f^lambda)^2 = n!.
The bars are log10 a_n, and the dots log10 of the sum of the degrees.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint


def partitions(n, top=None):
    if n == 0:
        yield ()
        return
    for k in range(min(n, top or n), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def hooks(lam):
    conj = [sum(1 for p in lam if p > j) for j in range(lam[0])] if lam else []
    out = 1
    for i, p in enumerate(lam):
        for j in range(p):
            out *= (p - j - 1) + (conj[j] - i - 1) + 1
    return out


def degree(lam):
    n = sum(lam)
    return math.factorial(n) // hooks(lam)


N = 10
A = [1, 1]
for n in range(2, N + 1):
    A.append(A[n - 1] + (n - 1) * A[n - 2])
COUNTS = A[1:]
assert COUNTS == [1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496]
for n in range(1, 8):
    brute = sum(1 for p in itertools.permutations(range(n)) if all(p[p[i]] == i for i in range(n)))
    assert brute == A[n]
DEGSUM = []
for n in range(1, N + 1):
    ds = [degree(lam) for lam in partitions(n)]
    assert sum(d * d for d in ds) == math.factorial(n)
    DEGSUM.append(sum(ds))
assert DEGSUM == COUNTS

ALT = ("A bar chart on a log scale, n from 1 to 10 across, 1 to 10 to the 4 up. The bars are the numbers of "
       "permutations with square 1, and a dot on top of each bar is the sum of the degrees f lambda; they agree: 1, "
       "2, 4, 10, 26, 76, 232, 764, 2620, 9496.")

SX, SY = 1.15, 1.35


@figure("a8-fsi-involutions", size=(FULL, 2.6), alt=ALT)
def involutions(c):
    xt = [SX * n for n in range(1, N + 1)]
    yt = [SY * k for k in range(5)]
    c.axes(0, SX * (N + 0.6), 0, SY * 4.25, xlabel="n", ylabel="", xticks=xt, yticks=yt,
           xticklabels=[str(n) for n in range(1, N + 1)], yticklabels=["1", "10", "10^2", "10^3", "10^4"])
    for n, a, d in zip(range(1, N + 1), COUNTS, DEGSUM):
        x, h = SX * n, SY * math.log10(a)
        if h > 0:
            c.path([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, h), (x - 0.3, h)], color="series1", width=0.5,
                   closed=True, fill=tint("series1", 0.8))
        y = SY * math.log10(d)
        c.point((x, y), None, color="series2", r=2.0)
        c.label((x, y), str(a), pos="above", size="scriptsize", gap=4.0)

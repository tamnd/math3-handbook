"""T3, Chapter 8, fig:ansg-prime-squarefree. The number R(n) of ways to write n <= 1200 as a prime plus a squarefree
number, and the main term S(n) li(n) at every 17th n. The checks go up to 2000.

The program checks R(1000) = 138, R(20) = 6, R(30) = 7, the constant 0.373956, and R(n) > 0 from n = 3 on."""
import numpy as np

from _anpt import li, moebius, primes
from mhb.figlib import FULL, figure

N, SHOWN = 2000, 1200
P = primes(10 ** 5)
free = np.abs(moebius(N))
R = np.zeros(N + 1, dtype=int)
for p in P:
    if p < N:
        R[p + 1:] += free[1:N + 1 - p]
assert R[20] == 6 and R[30] == 7 and R[100] == 21 and R[1000] == 138 and R[3:].min() > 0


def S(n):
    """The product over all primes: 1 - 1/(p(p-1)) for p not in n, and 1 for p | n."""
    s = 1.0
    for p in P:
        if n % p:
            s *= 1 - 1 / (p * (p - 1))
    return s


assert abs(S(1) - 0.373956) < 2e-6 and abs(S(1000) - 0.787275) < 2e-6
CROSS = [(n, S(n) * li(n)) for n in range(17, N + 1, 17)]
assert max(abs(R[n] - m) for n, m in CROSS) < 17
gap = [min(R[m:m + 100:2]) - max(R[m + 1:m + 100:2]) for m in range(300, N, 100)]
assert min(gap) > 0                               # from 300 on the two bands stay apart
last = range(SHOWN - 40, SHOWN + 1)
EVEN, ODD = [R[n] for n in last if n % 2 == 0], [R[n] for n in last if n % 2]
assert min(EVEN) > 135 and 170 < max(EVEN) < 185 and max(ODD) < 100
ALT = ("Points for n up to 1200. From n = 300 on they lie in two separate rising bands. The upper band, the even n, "
       "ends between 135 and 185, the lower one, the odd n, below 100. Each band consists of a few thinner strips. "
       "The crosses of the main term lie in or near the strips.")


@figure("t3-ansg-prime-squarefree", size=(FULL * 0.95, 3.0), aspect="auto", alt=ALT)
def prime_squarefree(c):
    c.axes(0, 12, 0, 20, xlabel="n", ylabel="", xticks=[3, 6, 9, 12], xticklabels=["300", "600", "900", "1200"],
           yticks=[5, 10, 15, 20], yticklabels=["50", "100", "150", "200"], over=0.5)
    c.points([(n / 100, R[n] / 10) for n in range(2, SHOWN + 1)], color="accent", r=0.65)
    for n, m in CROSS:
        if n > SHOWN:
            break
        x, y, dx, dy = n / 100, m / 10, 0.055, 0.17
        c.segment((x - dx, y - dy), (x + dx, y + dy), color="ink", width=0.6)
        c.segment((x - dx, y + dy), (x + dx, y - dy), color="ink", width=0.6)

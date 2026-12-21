"""D4, Chapter 3, fig:smm-prime-factors. The number of prime factors of the integers up to 10^6.

The method: a sieve finds the least prime factor of each n <= N = 10^6, and from it Omega(n), the number of prime
factors of n counted with multiplicity, and the number of distinct primes that divide n, as in alg:smm-prime-factors.
The bars are the fraction of the n <= N with Omega(n) = k for k = 0, ..., 12, and the dots the fraction with k
distinct prime factors. The dashed line is at ln ln N = 2.63. The program checks the counts 78 498 of the primes and
250 853 of the n with Omega(n) = 3, the mean 3.627 of Omega(n), the mean 2.854 of the number of distinct prime
factors, and that the mean of Omega(n) is within 0.1 of ln ln N + 1.03.
"""

import math

from mhb.figlib import WIDE, figure

N = 10 ** 6
LEAST = list(range(N + 1))
for p in range(2, math.isqrt(N) + 1):
    if LEAST[p] == p:
        for m in range(p * p, N + 1, p):
            if LEAST[m] == m:
                LEAST[m] = p
BIG, SMALL = [0] * (N + 1), [0] * (N + 1)
for n in range(2, N + 1):
    p = LEAST[n]
    m = n // p
    BIG[n] = BIG[m] + 1
    SMALL[n] = SMALL[m] + (m % p != 0)
LAW = [0] * 21
LAWD = [0] * 21
for n in range(1, N + 1):
    LAW[BIG[n]] += 1
    LAWD[SMALL[n]] += 1
assert LAW[1] == 78498 and LAW[3] == 250853 and max(BIG) == 19 and max(SMALL) == 7
MEAN = sum(BIG[1:]) / N
MEAND = sum(SMALL[1:]) / N
LNLN = math.log(math.log(N))
assert round(MEAN, 3) == 3.627 and round(MEAND, 3) == 2.854 and abs(MEAN - LNLN - 1.03) < 0.1
VARD = sum((s - MEAND) ** 2 for s in SMALL[1:]) / N
assert 0.9 < VARD < 1.0
FRAC = [c / N for c in LAW[:13]]
FRACD = [c / N for c in LAWD[:13]]
assert max(FRAC) < 0.26 and max(FRACD) < 0.39

ALT = ("A bar chart of the fraction of the integers up to one million with k prime factors counted with "
       "multiplicity, for k = 0 to 12. The bars rise from 0.08 at k = 1 to 0.25 at k = 3 and fall to almost 0 at "
       "k = 10. Dots give the same fractions for the distinct prime factors, with a peak of 0.38 at k = 3 and almost "
       "0 at k = 6. A dashed line marks ln ln 10^6 = 2.63.")


@figure("d4-smm-prime-factors", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def prime_factors(c):
    c.axes(-0.5, 12.5, 0, 0.4, xlabel="k", ylabel="", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0.1, 0.2, 0.3],
           origin=(-0.5, 0), zero="")
    for k, f in enumerate(FRAC):
        if f > 0:
            c.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, f), (k - 0.35, f)], color="series1", edge="series1",
                     width=0.5)
    for k, f in enumerate(FRACD):
        if f > 0:
            c.point((k, f), color="series2", r=2.0)
    c.segment((LNLN, 0), (LNLN, 0.41), color="ink", dash="dashed", width=0.8)
    c.label((LNLN, 0.41), r"\ln \ln 10^6", pos="left", size="footnotesize")

"""A5, Chapter 5, fig:ffld-irreducible-count. How many monic irreducible polynomials of degree n there are over F_2.

N_2(n) = (1/n) sum_{d | n} mu(d) 2^(n/d), by Moebius inversion of Gauss's count sum_{d | n} d N_2(d) = 2^n. Left:
the values N_2(n) for n = 1, ..., 20 on a log scale (base 2), as dots, against the curve 2^n / n. Right: the ratio
n N_2(n) / 2^n, the fraction of the elements of F_{2^n} whose minimal polynomial has degree n; it is 1/2 at n = 2,
3/4 at n = 3 and 4, and tends to 1. The program checks N_2 against Gauss's count and against the known values
2, 1, 2, 3, 6, 9, 18, 30, 56, 99 for n = 1, ..., 10.
"""

import math

from mhb.figlib import figure


def mu(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    return -r if n > 1 else r


def N(n, q=2):
    return sum(mu(d) * q ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


VALUES = [N(n) for n in range(1, 21)]
assert VALUES[:10] == [2, 1, 2, 3, 6, 9, 18, 30, 56, 99]
assert N(10) == 99 and N(20) == 52377
for n in range(1, 21):
    assert sum(d * N(d) for d in range(1, n + 1) if n % d == 0) == 2 ** n
    assert sum(mu(d) * 2 ** (n // d) for d in range(1, n + 1) if n % d == 0) % n == 0
RATIO = [n * N(n) / 2 ** n for n in range(1, 21)]
assert RATIO[1] == 0.5 and RATIO[2] == RATIO[3] == 0.75 and RATIO[19] > 0.999

ALT = ("Two plots for n from 1 to 20. Left: dots at the base 2 logarithm of the number of monic irreducible "
       "polynomials of degree n over F 2, which lie on or just below the curve of the logarithm of 2 to the n over n, "
       "reaching about 15.7 at n equal to 20. Right: dots at n times that number over 2 to the n, starting at 1, "
       "dropping to one half at n equal to 2 and then climbing back to 1, with a dashed line at height 1.")


@figure("a5-ffld-irreducible-count", size=(5.3, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def count(a, b):
    a.axes(0, 20.5, 0, 16.5, xlabel="n", ylabel=r"\log_2", xticks=[5, 10, 15, 20], yticks=[4, 8, 12, 16])
    a.function(lambda x: x - math.log2(x), 0.6, 20.3, color="accent", width=1.0)
    for n, v in enumerate(VALUES, 1):
        a.point((n, math.log2(v)), r=1.4)
    a.label((15.5, 15.5 - math.log2(15.5)), r"2^n/n", pos="above left", size="footnotesize", color="accent")
    a.label((12, 6), r"N_2(n)", pos="center", size="footnotesize")
    a.view(-2.5, 22, -2.5, 18.5)
    b.axes(0, 20.5, 0, 1.12, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1],
           yticklabels=["1/2", "1"])
    b.segment((0, 1), (20.5, 1), color="accent", dash="dashed", width=0.6)
    for n, v in enumerate(RATIO, 1):
        b.point((n, v), r=1.4)
    b.label((12, 0.55), r"n N_2(n) / 2^n", pos="center", size="footnotesize")
    b.view(-2.5, 22, -0.17, 1.28)

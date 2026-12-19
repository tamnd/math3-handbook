"""A6, Chapter 9, fig:flen-length. The length of Z/n, the number Omega(n) of prime factors, for n = 1 to 30.

Bars of height Omega(n), the primes in the accent colour and the other n in the ink colour. Ticks at n = 5, 10, ...,
30 and at the heights 1 to 4. The program computes Omega by trial division and checks that the tallest bars are
n = 16 and n = 24, of height 4.
"""

from mhb.figlib import FULL, figure


def omega(n):
    k, p = 0, 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            k += 1
        p += 1
    return k + (n > 1)


NS = range(1, 31)
OM = {n: omega(n) for n in NS}
assert max(OM.values()) == 4 and [n for n in NS if OM[n] == 4] == [16, 24]
PRIMES = [n for n in NS if OM[n] == 1]
assert len(PRIMES) == 10

ALT = ("A bar chart of the length of Z mod n for n from 1 to 30. The bar of n has the height of the number of prime "
       "factors of n, counted with multiplicity. The ten primes have bars of height 1 in the accent colour. The "
       "bars of 16 and 24 are the tallest, of height 4.")

SX, SY = 0.17, 0.4


@figure("a6-flen-length", size=(FULL, 1.9), alt=ALT)
def length(c):
    c.path([(0, 0), (SX * 31, 0)], color="muted", width=0.5)
    c.path([(0, 0), (0, SY * 4.4)], color="muted", width=0.5)
    for h in range(1, 5):
        c.path([(-0.05, SY * h), (SX * 31, SY * h)], color="light", width=0.3)
        c.label((-0.08, SY * h), str(h), pos="left", size="footnotesize", color="muted")
    for n in NS:
        if OM[n]:
            c.path([(SX * n, 0), (SX * n, SY * OM[n])], color="accent" if n in PRIMES else "ink", width=4.0)
        if n % 5 == 0:
            c.label((SX * n, -0.05), str(n), pos="below", size="footnotesize", color="muted")
    c.label((SX * 31.5, 0), "n", pos="right", size="footnotesize", color="muted")
    c.label((0, SY * 4.6), r"\ell(\mathbb{Z}/n)", pos="above", size="footnotesize", color="muted")

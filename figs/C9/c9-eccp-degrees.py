"""C9, Chapter 7, fig:eccp-degrees. The embedding degrees of the prime orders of curves over F_1019.

The Hasse interval for p = 1019 is 957 <= n <= 1083. The program lists its primes n other than 1019, 17 of them,
and computes the embedding degree k, the order of 1019 modulo n. It asserts k = 340 for n = 1021, the order of the
curve y^2 = x^3 - 3x + 41, and k = 12 for n = 1033, the order of y^2 = x^3 + x + 20; it counts the points of both
curves. A count of all 1037342 curves y^2 = x^3 + ax + b over F_1019 (a Go program, too slow for this script) found
each of these primes as an order. The bars show log k.
"""

import math

from mhb.figlib import figure, style, tint

p = 1019


def isprime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def degree(n):
    k, x = 1, p % n
    while x != 1:
        x, k = x * p % n, k + 1
    return k


def count(a, b):
    sq = {y * y % p for y in range(1, p)}
    return p + 1 + sum(0 if r == 0 else (1 if r in sq else -1) for r in ((x ** 3 + a * x + b) % p for x in range(p)))


lo, hi = p + 1 - math.isqrt(4 * p), p + 1 + math.isqrt(4 * p)
assert (lo, hi) == (957, 1083) and (lo - 1 - p - 1) ** 2 > 4 * p and (hi + 1 - p - 1) ** 2 > 4 * p
NS = [n for n in range(lo, hi + 1) if isprime(n) and n != p]
KS = [degree(n) for n in NS]
assert len(NS) == 17
assert degree(1021) == 340 and degree(1033) == 12 and min(KS) == 12
assert sorted(KS)[1] == 35 and degree(1051) == 35
assert count(-3, 41) == 1021 and count(1, 20) == 1033
assert sum(k == n - 1 for n, k in zip(NS, KS)) == 6

ALT = ("A bar chart with one bar for each of the 17 primes between 957 and 1083 other than 1019, on a logarithmic "
       "scale from 1 to 1000. Most bars reach above 100. The bar for 1021 reaches 340. The bar for 1033 reaches only "
       "12, and the bar for 1051 reaches 35.")


@figure("c9-eccp-degrees", size=(5.0, 2.2), aspect="auto", alt=ALT)
def degrees(c):
    c.view(-2.4, 17.6, -0.75, 3.5)
    for j, (n, k) in enumerate(zip(NS, KS)):
        y = math.log10(k)
        hot = n in (1021, 1033)
        c.polygon([(j + 0.15, 0), (j + 0.85, 0), (j + 0.85, y), (j + 0.15, y)],
                  fill=tint("accent", 0.2 if hot else 0.7), color="accent", width=style.CONSTR)
        if n in (967, 1021, 1033, 1051, 1069):
            c.label((j + 0.5, 0), str(n), pos="below", size="scriptsize", gap=2)
        if n in (1021, 1033, 1051):
            c.label((j + 0.5, y), str(k), pos="above", size="scriptsize", gap=2)
    c.segment((0, 0), (17, 0), width=style.AXIS)
    c.segment((0, 0), (0, 3.2), width=style.AXIS)
    for e in range(4):
        c.segment((-0.25, e), (0, e), width=style.AXIS)
        c.label((0, e), str(10 ** e), pos="left", size="footnotesize", gap=3)
    c.label((-1.9, 3.35), "k", size="footnotesize")
    c.label((8.5, -0.55), "n", size="footnotesize")

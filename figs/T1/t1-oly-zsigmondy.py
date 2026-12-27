"""T1, Chapter 12, fig:oly-zsigmondy. The primitive prime factors of 2^n - 1 for n <= 24.

A prime p is a primitive prime factor of 2^n - 1 if it divides 2^n - 1 and no 2^k - 1 with k < n, that is, if 2 has
order n modulo p. The program factors 2^n - 1 for n = 2, ..., 24, keeps the primes of order n and plots log_10 p
against n. Every such p is 1 modulo n, so all dots lie above the line p = n + 1. The value n = 6 has none, since
2^6 - 1 = 63 = 3^2 · 7 and 3 | 2^2 - 1, 7 | 2^3 - 1. For n = 1 the number 2 - 1 = 1 has no prime factor at all.
"""

import math

from mhb.figlib import FULL, figure


def factor(n):
    ps, p = [], 2
    while p * p <= n:
        while n % p == 0:
            ps.append(p)
            n //= p
        p += 1
    return ps + ([n] if n > 1 else [])


def order2(p):
    k, x = 1, 2 % p
    while x != 1:
        x, k = x * 2 % p, k + 1
    return k


PRIM = {n: sorted({p for p in factor(2 ** n - 1) if order2(p) == n}) for n in range(2, 25)}
assert [n for n, ps in PRIM.items() if not ps] == [6]
assert all(p % n == 1 for n, ps in PRIM.items() for p in ps)
assert PRIM[11] == [23, 89] and PRIM[23] == [47, 178481] and PRIM[12] == [13]

ALT = ("Dots for n from 2 to 24, at the height log base 10 of each primitive prime factor of 2 to the n minus 1. "
       "There are one or two dots per n; the lowest is 3 at n = 2 and the highest 524287 at n = 19. The column at n "
       "= 6 is empty and marked. A dashed line, log of n plus 1, passes through the lowest dots, and no dot lies "
       "below it.")


@figure("t1-oly-zsigmondy", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 25, 0, 6, xlabel="n", ylabel=r"\log_{10} p", xticks=[1, 6, 12, 18, 24], yticks=[1, 2, 3, 4, 5],
           over=0.6)
    c.function(lambda x: math.log10(x + 1), 1, 24.5, color="muted", dash="dashed", width=0.5)
    for n, ps in PRIM.items():
        for p in ps:
            c.point((n, math.log10(p)), color="series1", r=1.3)
    c.point((6, 0.2), color="series2", hollow=True, r=1.6)
    c.label((6, 0.2), r"2^6 - 1 = 3^2 \cdot 7", pos="right", size="scriptsize", color="series2")
    for n in (11, 23):
        for p in PRIM[n]:
            c.label((n, math.log10(p)), str(p), pos="left", size="tiny", math=False)
    c.label((24.5, math.log10(25.5)), "p = n + 1", pos="below left", size="tiny", math=False, color="muted")

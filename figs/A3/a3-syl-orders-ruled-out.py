"""A3, Chapter 5, fig:syl-orders-ruled-out. The orders below 200 that the Sylow counts leave open for a simple group.

The program runs the sieve of alg:syl-sieve on the orders 2 to 199: it drops the prime powers and the orders where
some prime p has n_p = 1 forced by the third theorem. It finds the 22 orders 12, 24, ..., 192, the same list as the
test of examples/A3/sylow. Only two of them, 60 and 168, are orders of simple groups that are not cyclic.
"""

from mhb.figlib import FULL, figure


def primes(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def admissible(n, p):
    m = n
    while m % p == 0:
        m //= p
    return [d for d in range(1, m + 1) if m % d == 0 and d % p == 1]


OPEN = [n for n in range(2, 200) if len(primes(n)) > 1 and all(len(admissible(n, p)) > 1 for p in primes(n))]
assert OPEN == [12, 24, 30, 36, 48, 56, 60, 72, 80, 90, 96, 105, 108, 112, 120, 132, 144, 150, 160, 168, 180,
                192]
SIMPLE = [60, 168]

ALT = ("Four rows of 50 small ticks for the numbers 0 to 199. Most ticks are short and grey. The 22 orders that the "
       "Sylow counts leave open, from 12 to 192, have tall ticks with their numbers written above them, and the two "
       "orders 60 and 168 of simple groups are coloured and marked with a dot.")


@figure("a3-syl-orders-ruled-out", size=(FULL, 2.4), alt=ALT)
def strip(c):
    s = 0.12
    for row in range(4):
        y = -row * 0.9
        c.segment((0, y), (49 * s, y), color="light", width=0.5)
        c.text((-0.1, y), f"{50 * row}", pos="left", size="scriptsize", color="muted")
        for k in range(50):
            n = 50 * row + k
            x = k * s
            if n in OPEN:
                col = "accent" if n in SIMPLE else "ink"
                c.segment((x, y), (x, y + 0.32), color=col, width=1.1)
                c.label((x, y + 0.32), str(n), pos="above", size="tiny", color=col)
                if n in SIMPLE:
                    c.point((x, y), color="accent", r=2.0)
            else:
                c.segment((x, y), (x, y + 0.08), color="muted", width=0.4)

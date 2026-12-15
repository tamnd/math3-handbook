"""A3, Chapter 8, fig:fab-units. For which n <= 60 is the group U(n) of units mod n cyclic?

The cell n is shaded when U(n) has an element of order phi(n), that is, when U(n) is cyclic. The program finds the orders
by brute force and checks the answer against the rule: U(n) is cyclic exactly when n is 1, 2, 4, p^k or 2 p^k for an
odd prime p.
"""

from math import gcd

from mhb.figlib import FULL, figure


def cyclic(n):
    units = [a for a in range(1, n + 1) if gcd(a, n) == 1]
    phi = len(units)
    for a in units:
        x, k = a % n, 1
        while x != 1 % n:
            x, k = x * a % n, k + 1
        if k == phi:
            return True
    return False


def odd_prime_power(m):
    if m < 3 or m % 2 == 0:
        return False
    p = next(q for q in range(3, m + 1) if m % q == 0)
    while m % p == 0:
        m //= p
    return m == 1


def rule(n):
    return n in (1, 2, 4) or odd_prime_power(n) or (n % 2 == 0 and odd_prime_power(n // 2))


CYC = {n: cyclic(n) for n in range(1, 61)}
assert all(CYC[n] == rule(n) for n in CYC)
NOT = [n for n in CYC if not CYC[n]]
assert NOT[:6] == [8, 12, 15, 16, 20, 21]

ALT = ("A grid of the numbers 1 to 60 in six rows of ten. The cells of the n for which U(n) is cyclic are shaded: 1 to "
       "7, 9, 10, 11, 13, 14 and so on. The unshaded cells start with 8, 12, 15, 16, 20 and 21, and include every "
       "multiple of 4 from 8 on.")


@figure("a3-fab-units", size=(FULL, 1.9), alt=ALT)
def units(c):
    for n in range(1, 61):
        i, j = divmod(n - 1, 10)
        x, y = j, -i
        sq = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        if CYC[n]:
            c.region(sq, color="series1", k=0.7, edge="muted", width=0.4)
        else:
            c.polygon(sq, color="muted", width=0.4)
        c.label((x + 0.5, y + 0.5), str(n), pos="center", size="scriptsize")

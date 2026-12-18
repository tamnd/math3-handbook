"""A5, Chapter 10, fig:cgal-opening. The factor patterns of x^5 - 4x + 2 modulo the first 200 primes.

For each prime p that does not divide the discriminant -212144 = -2^4 * 13259, the program factors x^5 - 4x + 2
over F_p by distinct-degree factorization and records the degrees of the factors. Only p = 2 is left out, so 199
primes remain. The bars are the shares of the seven patterns; the outlined bars are the shares of the seven cycle
types in S_5: 1, 10, 15, 20, 20, 30 and 24 elements of 120. The counts agree with examples/A5/galoisgroup.
"""

from fractions import Fraction
from math import comb, factorial

from mhb.figlib import figure


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a, m, p):
    a = trim(a[:])
    inv = pow(m[-1], -1, p)
    while len(a) >= len(m):
        c, s = a[-1] * inv % p, len(a) - len(m)
        for i, x in enumerate(m):
            a[s + i] = (a[s + i] - c * x) % p
        trim(a)
    return a


def pmul(a, b, m, p):
    r = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return pmod(r, m, p)


def ppow(a, n, m, p):
    r, b = [1], pmod(a, m, p)
    while n:
        if n & 1:
            r = pmul(r, b, m, p)
        b, n = pmul(b, b, m, p), n >> 1
    return r


def pgcd(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, pmod(a, b, p)
    return a


def pdiv(a, b, p):
    a, q = trim(a[:]), [0] * max(len(a) - len(b) + 1, 1)
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b):
        c, s = a[-1] * inv % p, len(a) - len(b)
        q[s] = c
        for i, x in enumerate(b):
            a[s + i] = (a[s + i] - c * x) % p
        trim(a)
    return trim(q)


def pattern(f, p):
    g, out, h, d = [x % p for x in f], [], [0, 1], 1
    while 2 * d <= len(g) - 1:
        h = ppow(h, p, g, p)
        hx = h + [0] * max(0, 2 - len(h))
        hx[1] = (hx[1] - 1) % p
        c = pgcd(g, trim(hx), p)
        k = (len(c) - 1) // d
        out += [d] * k
        if k:
            g = pdiv(g, c, p)
            h = pmod(h, g, p)
        d += 1
    if len(g) > 1:
        out.append(len(g) - 1)
    return tuple(sorted(out))


def primes(n):
    ps, m = [], 2
    while len(ps) < n:
        if all(m % q for q in ps if q * q <= m):
            ps.append(m)
        m += 1
    return ps


F = [2, -4, 0, 0, 0, 1]  # x^5 - 4x + 2, lowest degree first
DISC = -212144
assert DISC == -(2**4) * 13259
PATS = [(1, 1, 1, 1, 1), (1, 1, 1, 2), (1, 2, 2), (1, 1, 3), (2, 3), (1, 4), (5,)]
NAMES = ["1^5", "1^3 2", "1\\,2^2", "1^2 3", "2\\,3", "1\\,4", "5"]
COUNT = {pt: 0 for pt in PATS}
used = 0
for p in primes(200):
    if DISC % p == 0:
        continue
    COUNT[pattern(F, p)] += 1
    used += 1
assert used == 199
assert [COUNT[pt] for pt in PATS] == [1, 10, 29, 31, 35, 52, 41]


def classes(pt):  # the number of permutations of 5 points with cycle type pt
    n, k = 5, factorial(5)
    for c in set(pt):
        m = pt.count(c)
        k //= c**m * factorial(m)
    return k


S5 = [Fraction(classes(pt), 120) for pt in PATS]
assert [classes(pt) for pt in PATS] == [1, 10, 15, 20, 20, 30, 24] and sum(S5) == 1 and comb(5, 2) == 10

ALT = ("A bar chart with seven pairs of bars, one pair for each way x to the fifth minus 4 x plus 2 can factor "
       "modulo a prime: five linear factors, three linear and a quadratic, a linear and two quadratics, two linear "
       "and a cubic, a quadratic and a cubic, a linear and a quartic, and irreducible. The solid bars are the "
       "shares among 199 primes: 1, 10, 29, 31, 35, 52 and 41. The dashed outlined bars beside them are the shares "
       "of the cycle types in S 5: 1, 10, 15, 20, 20, 30 and 24 out of 120. The two sets of bars are close.")


@figure("a5-cgal-opening", size=(5.3, 2.6), alt=ALT)
def opening(c):
    W, H = 0.32, 12.0  # bar width, height of a share of 1
    c.segment((-0.3, 0), (7 * 1.0 - 0.1, 0), color="ink", width=0.6)
    for y in (0.1, 0.2, 0.3):
        c.segment((-0.3, y * H), (6.9, y * H), color="light", width=0.4)
        c.label((-0.3, y * H), f"{y:.1f}", pos="left", size="scriptsize", color="muted", math=False)
    for i, pt in enumerate(PATS):
        obs, exp = COUNT[pt] / used, float(S5[i])
        x = i * 1.0
        c.polygon([(x - W, 0), (x, 0), (x, obs * H), (x - W, obs * H)], fill="series1", color="series1", width=0.5)
        c.polygon([(x, 0), (x + W, 0), (x + W, exp * H), (x, exp * H)], color="series2", width=0.8, dash="dashed")
        c.label((x, 0), NAMES[i], pos="below", size="scriptsize")
    c.text((0.2, 3.75), "199 primes", pos="right", color="series1", size="footnotesize")
    c.text((0.2, 3.35), "cycle types of $S_5$", pos="right", color="series2", size="footnotesize")

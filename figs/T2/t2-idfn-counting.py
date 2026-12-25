"""T2, Chapter 3, fig:idfn-counting. The number of ideals of norm at most X in Z[cbrt(2)], for X <= 100.

The number of ideals of norm n is multiplicative in n. At a prime p it follows from the degrees of the prime ideals over
p, which are the degrees of the irreducible factors of x^3 - 2 mod p. The program checks this for n <= 40 by a search
through all matrices in Hermite normal form, and it checks the values 9, 43 and 82.
"""

from mhb.figlib import WIDE, figure

N = 100


def degrees(p):
    """The residue degrees of the prime ideals over p."""
    roots = [x for x in range(p) if (x ** 3 - 2) % p == 0]
    if p in (2, 3):
        return [1]                                       # x^3 - 2 is a cube mod p, and 2 and 3 ramify
    return {0: [3], 1: [1, 2], 3: [1, 1, 1]}[len(roots)]


def by_primes(limit):
    count = [0] + [1] + [0] * (limit - 1)
    for p in range(2, limit + 1):
        if any(p % q == 0 for q in range(2, p)):
            continue
        for f in degrees(p):
            for n in range(p ** f, limit + 1):           # multiply by 1/(1 - T^(p^f)) as a Dirichlet series
                if n % p ** f == 0:
                    count[n] += count[n // p ** f]
    return count


def is_ideal(a, b, c, d, e, f):
    """Is the span of (a, b, c), (0, d, e), (0, 0, f) in the basis 1, t, t^2 closed under t, with t^3 = 2?"""
    for x, y, z in ((a, b, c), (0, d, e), (0, 0, f)):
        u, v, w = 2 * z, x, y                            # t(x + y t + z t^2)
        if u % a:
            return False
        k = u // a
        v, w = v - k * b, w - k * c
        if v % d or (w - v // d * e) % f:
            return False
    return True


COUNT = by_primes(N)
for n in range(1, 41):
    found = sum(is_ideal(a, b, c, d, e, n // a // d) for a in range(1, n + 1) if n % a == 0
                for d in range(1, n // a + 1) if n // a % d == 0
                for b in range(d) for c in range(n // a // d) for e in range(n // a // d))
    assert found == COUNT[n], (n, found, COUNT[n])
TOTAL = [sum(COUNT[:n + 1]) for n in range(N + 1)]
assert (TOTAL[10], TOTAL[50], TOTAL[100]) == (9, 43, 82)

ALT = ("A staircase from (0, 0) to X = 100 and the height 82. It stays near a straight line through the origin. The "
       "points (10, 9), (50, 43) and (100, 82) are marked.")


@figure("t2-idfn-counting", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 100, 0, 80, xlabel="X", ylabel="", xticks=[20, 40, 60, 80, 100], yticks=[20, 40, 60, 80], over=7)
    pts = [(1, 0)]
    for n in range(1, N + 1):
        pts += [(n, TOTAL[n]), (min(n + 1, N), TOTAL[n])]
    c.curve(pts, width=1.0)
    for n in (10, 50, 100):
        c.point((n, TOTAL[n]), str(TOTAL[n]), pos="above left", color="ink", size="footnotesize")

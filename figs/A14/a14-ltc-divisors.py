"""A14, Chapter 1, fig:ltc-divisors. The twelve divisors of 60 ordered by divisibility. Checked: the divisors and the
lines are computed (a line from a to b when b / a is a prime), 12 or 20 has join 60 and meet 4 (lcm and gcd), every
element is drawn in the row of its number of prime factors, no two elements share a place, and no line passes
through an element other than its two ends."""

import math

from mhb.figlib import figure

N = 60
D = [d for d in range(1, N + 1) if N % d == 0]
assert len(D) == 12
PRIMES = {2, 3, 5}
LINES = [(a, b) for a in D for b in D if b % a == 0 and b // a in PRIMES]
assert len(LINES) == 20


def expo(d):
    """The exponents of 2, 3 and 5 in d."""
    out = []
    for p in (2, 3, 5):
        k = 0
        while d % p == 0:
            d //= p
            k += 1
        out.append(k)
    return out


# A place for each divisor: the exponents of 2, 3 and 5 move it along three directions, and each prime factor
# moves it one row up.
U, V, W = (-1.0, 1.0), (0.3, 1.0), (1.0, 1.0)
AT = {d: (expo(d)[0] * U[0] + expo(d)[1] * V[0] + expo(d)[2] * W[0], sum(expo(d))) for d in D}
assert len(set(AT.values())) == 12
assert all(AT[b][1] == AT[a][1] + 1 for a, b in LINES)


def dist(p, a, b):
    """The distance of the point p from the segment ab."""
    (px, py), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


assert all(dist(AT[d], AT[a], AT[b]) > 0.25 for a, b in LINES for d in D if d not in (a, b))

A, B = 12, 20
JOIN, MEET = math.lcm(A, B), math.gcd(A, B)
assert (JOIN, MEET) == (60, 4)
MARKED = {A, B, JOIN, MEET}

ALT = ("The divisors of 60 as dots in five rows, with lines for the steps by a prime. The bottom row has 1. The next "
       "row has 2, 3 and 5. Then come 4, 6, 10 and 15, then 12, 20 and 30, and 60 is at the top. The dots of 12 and "
       "20, of their join 60 and of their meet 4 are in color.")


@figure("a14-ltc-divisors", size=(2.9, 2.4), alt=ALT)
def divisors(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], color="ink", width=0.6)
    for d in D:
        c.point(AT[d], label=str(d), pos="left" if AT[d][0] < -0.4 else "right", r=2.0,
                color="accent" if d in MARKED else "ink", lcolor="ink", halo=True)

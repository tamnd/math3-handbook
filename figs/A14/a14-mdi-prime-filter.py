"""A14, Chapter 2, fig:mdi-prime-filter. The twelve divisors of 60 with the prime filter of the multiples of 4 marked.
Checked: the filter is computed as the multiples of 4 among the divisors, it is a proper filter (closed under gcd and
under multiples) and prime (lcm(a, b) in it gives a or b in it), its complement is the set of the divisors of 30, the
lines are the steps by a prime, and no line passes through an element other than its two ends."""

import math

from mhb.figlib import figure

D = [d for d in range(1, 61) if 60 % d == 0]
LINES = [(a, b) for a in D for b in D if b % a == 0 and b // a in (2, 3, 5)]
assert len(D) == 12 and len(LINES) == 20


def expo(d):
    out = []
    for p in (2, 3, 5):
        k = 0
        while d % p == 0:
            d //= p
            k += 1
        out.append(k)
    return out


U, V, W = (-1.3, 1.0), (0.4, 1.0), (1.3, 1.0)
AT = {d: (expo(d)[0] * U[0] + expo(d)[1] * V[0] + expo(d)[2] * W[0], sum(expo(d))) for d in D}
assert len(set(AT.values())) == 12


def dist(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


assert all(dist(AT[d], AT[a], AT[b]) > 0.25 for a, b in LINES for d in D if d not in (a, b))

F = {d for d in D if d % 4 == 0}
assert F == {4, 12, 20, 60} and len(F) < len(D)
assert all(math.gcd(a, b) in F for a in F for b in F) and all(b in F for a in F for b in D if b % a == 0)
assert all(a in F or b in F for a in D for b in D if math.lcm(a, b) in F)
assert set(D) - F == {d for d in D if 30 % d == 0}

ALT = ("The divisors of 60 as dots in five rows, with lines for the steps by a prime: 1; then 2, 3, 5; then 4, 6, 10, "
       "15; then 12, 20, 30; then 60. The dots of 4, 12, 20 and 60 are filled and in color. The other eight dots, "
       "the divisors of 30, are hollow.")


@figure("a14-mdi-prime-filter", size=(3.0, 2.4), alt=ALT)
def prime_filter(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], color="accent" if a in F and b in F else "ink", width=0.6)
    for d in D:
        c.point(AT[d], label=str(d), pos="left" if AT[d][0] < -0.4 else "right", r=2.2,
                color="accent" if d in F else "ink", hollow=d not in F, lcolor="ink", halo=True)

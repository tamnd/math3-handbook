"""A14, Chapter 2, fig:mdi-representation. The divisors of 60 and their images under sigma, the map to the sets of
prime filters. Checked: the prime filters are computed by brute force as the proper filters F with lcm(a, b) in F
giving a or b in F; there are four, the multiples of 2, 4, 3 and 5; sigma is injective and sends lcm to union and gcd
to intersection; its image is the set of the subsets that contain 2 whenever they contain 4; both panels use the same
places, and no line passes through a label other than its two ends."""

import math
from itertools import combinations

from mhb.figlib import figure

D = [d for d in range(1, 61) if 60 % d == 0]
LINES = [(a, b) for a in D for b in D if b % a == 0 and b // a in (2, 3, 5)]


def is_prime_filter(f):
    return (0 < len(f) < len(D) and all(math.gcd(a, b) in f for a in f for b in f)
            and all(b in f for a in f for b in D if b % a == 0)
            and all(a in f or b in f for a in D for b in D if math.lcm(a, b) in f))


PF = [set(f) for k in range(1, 12) for f in combinations(D, k) if is_prime_filter(set(f))]
NAME = {min(f): f for f in PF}
assert sorted(NAME) == [2, 3, 4, 5] and all(NAME[q] == {d for d in D if d % q == 0} for q in NAME)
ORDER = [2, 4, 3, 5]


def sigma(a):
    return frozenset(q for q in ORDER if a in NAME[q])


assert len({sigma(a) for a in D}) == 12
assert all(sigma(math.lcm(a, b)) == sigma(a) | sigma(b) and sigma(math.gcd(a, b)) == sigma(a) & sigma(b)
           for a in D for b in D)
IMAGE = {frozenset(s) for k in range(5) for s in combinations(ORDER, k) if 4 not in s or 2 in s}
assert {sigma(a) for a in D} == IMAGE


def expo(d):
    out = []
    for p in (2, 3, 5):
        k = 0
        while d % p == 0:
            d //= p
            k += 1
        out.append(k)
    return out


U, V, W = (-1.4, 1.0), (0.45, 1.0), (1.4, 1.0)
AT = {d: (expo(d)[0] * U[0] + expo(d)[1] * V[0] + expo(d)[2] * W[0], sum(expo(d))) for d in D}


def dist(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


assert all(dist(AT[d], AT[a], AT[b]) > 0.3 for a, b in LINES for d in D if d not in (a, b))


def setname(s):
    if not s:
        return r"\varnothing"
    return r"\{" + ",".join(str(q) for q in ORDER if q in s) + r"\}"


ALT = ("Two copies of the same diagram in five rows. On the left the dots are the divisors of 60: 1; then 2, 3, 5; "
       "then 4, 6, 10, 15; then 12, 20, 30; then 60. On the right each divisor is replaced by the set of the numbers "
       "among 2, 4, 3, 5 that divide it: the empty set; then {2}, {3}, {5}; then {2,4}, {2,3}, {2,5}, {3,5}; then "
       "{2,4,3}, {2,4,5}, {2,3,5}; then {2,4,3,5}.")


def hasse(c, names):
    for a, b in LINES:
        c.segment(AT[a], AT[b], color="ink", width=0.5)
    for d in D:
        c.label(AT[d], names[d], pos="center", size="scriptsize", halo=True)


@figure("a14-mdi-representation", size=(4.6, 2.3), panels=2, cols=2, alt=ALT)
def representation(c1, c2):
    hasse(c1, {d: str(d) for d in D})
    hasse(c2, {d: setname(sigma(d)) for d in D})

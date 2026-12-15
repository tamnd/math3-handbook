"""T1, Chapter 6, fig:sqs-gaussian-plane. The Gaussian primes of norm below 400.

A Gaussian integer a + bi is prime when ab = 0 and the other coordinate is, up to sign, a prime 3 (mod 4), or when
ab != 0 and a^2 + b^2 is a prime. There are 316 with norm below 400. The program checks the count and that the set is
symmetric under the four units and under conjugation.
"""

import math

from mhb.figlib import figure


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def gprime(a, b):
    if a == 0 or b == 0:
        m = abs(a + b)
        return is_prime(m) and m % 4 == 3
    return is_prime(a * a + b * b)


PTS = [(a, b) for a in range(-20, 21) for b in range(-20, 21) if a * a + b * b < 400 and gprime(a, b)]
S = set(PTS)
assert len(PTS) == 316
assert all((-b, a) in S and (a, -b) in S for a, b in PTS)
AXIS = [p for p in PTS if p[0] * p[1] == 0]
assert len(AXIS) == 16

ALT = ("The Gaussian primes a + bi with a squared plus b squared below 400, as dots in the plane inside a dashed "
       "circle of radius 20. The pattern has the symmetry of a square: it is unchanged by quarter turns and by "
       "reflection in the axes. On the axes only the points 3, 7, 11 and 19 and their multiples by the units appear "
       "(orange). The point 1 + i and its associates sit next to the origin.")


@figure("t1-sqs-gaussian-plane", size=(2.9, 2.9), alt=ALT)
def plane(c):
    c.view(-21, 21, -21, 21)
    c.segment((-21, 0), (21, 0), color="light", width=0.4)
    c.segment((0, -21), (0, 21), color="light", width=0.4)
    c.circle((0, 0), 20, color="muted", width=0.4, dash="dashed")
    for p in PTS:
        c.point(p, color="series2" if p in AXIS else "series1", r=0.9)
    c.label((20, 0), "20", pos="below right", size="tiny", math=False, color="muted")

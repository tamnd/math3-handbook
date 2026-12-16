"""A4, Chapter 4, fig:ufd-gaussian-primes. The Gaussian primes of norm at most 400.

A Gaussian integer a + bi with a, b both nonzero is prime when a^2 + b^2 is a prime of Z. A Gaussian integer on an axis
is prime when it is a unit times a prime p of Z with p = 3 (mod 4). The program counts 316 primes of norm at most 400,
the same count as the Go test of examples/A4/gaussint, and checks the symmetries under i and under conjugation.
"""

from mhb.figlib import WIDE, figure, style

R = 20


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def gaussian_prime(a, b):
    if a and b:
        return is_prime(a * a + b * b)
    m = abs(a) + abs(b)
    return is_prime(m) and m % 4 == 3


PRIMES = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)
          if a * a + b * b <= R * R and gaussian_prime(a, b)]
assert len(PRIMES) == 316
S = set(PRIMES)
assert all((-b, a) in S and (a, -b) in S for a, b in PRIMES)
AXIS = sorted(a for a, b in PRIMES if b == 0 and a > 0)
assert AXIS == [3, 7, 11, 19]

ALT = ("A square plot from -20 to 20 in both coordinates, with the real and imaginary axes and a circle of radius 20 "
       "around the origin. Inside the circle are 316 dots at the Gaussian primes. On each axis the dots sit at 3, 7, "
       "11 and 19 and their negatives. The pattern looks the same after a quarter turn and after a reflection in the "
       "real axis.")


@figure("a4-ufd-gaussian-primes", size=(WIDE, 3.5), aspect="equal", alt=ALT)
def gaussian_primes(c):
    c.path([(-R - 1.5, 0), (R + 2.5, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -R - 1.5), (0, R + 2.5)], color="muted", width=style.AXIS, arrow="->")
    c.circle((0, 0), R, color="muted", width=style.AXIS, dash="dashed")
    for p in PRIMES:
        c.point(p, r=1.1, color="accent")
    for a in AXIS:
        c.label((a, 0), str(a), pos="below", size="scriptsize", gap=2.5)
    c.label((R, 0), "20", pos="below right", size="scriptsize", color="muted")

"""Class numbers and values L(1, chi_D) for the figures of T3, Chapter 8."""
from math import gcd, log, pi, sin, sqrt

from _anzr import chi, fundamental


def class_numbers(X):
    """The list h of the class numbers: h[n] counts the reduced primitive forms of the discriminant -n, n <= X."""
    h = [0] * (X + 1)
    a = 1
    while 3 * a * a <= X:
        for b in range(a + 1):
            for c in range(a, (X + b * b) // (4 * a) + 1):
                if gcd(gcd(a, b), c) == 1:
                    h[4 * a * c - b * b] += 1 if b in (0, a) or a == c else 2
        a += 1
    return h


def l_one(D):
    """L(1, chi_D) for a fundamental discriminant D != 1, from the finite sums of Chapter 4."""
    v, q = chi(D), abs(D)
    if D < 0:
        return -pi / q ** 1.5 * sum(a * v[a] for a in range(q))
    return -sum(v[a] * log(sin(pi * a / q)) for a in range(1, q)) / sqrt(q)


H = class_numbers(2000)
assert [H[n] for n in (3, 4, 15, 23, 47, 71, 95, 163)] == [1, 1, 2, 3, 5, 7, 8, 1]
NEGATIVE = [-n for n in range(2000, 2, -1) if fundamental(-n)]
assert all(abs(l_one(D) - pi * H[-D] / sqrt(-D)) < 1e-10 for D in NEGATIVE if -1000 <= D < -4)

"""T4, Chapter 10, fig:cmul-gaussian.

The Frobenius endomorphisms A +- B[i] of y^2 = x^3 - x over F_p, drawn as the Gaussian integers A +- Bi, for the
21 primes p = 1 (mod 4) below 200. Here p = A^2 + B^2 with B even and A + B = 1 (mod 4). The 42 filled dots lie
on circles of radius sqrt(p), drawn for p = 5, 13 and 197. Small grey dots mark the points of
1 + (2 + 2i)Z[i] in the window, and every filled dot is one of them.

The method: for each prime the program finds A and B by search, checks that A is unique and that
p + 1 - 2A is the number of points of y^2 = x^3 - x over F_p, counted by Euler's criterion, and checks that
each A +- Bi lies in 1 + (2 + 2i)Z[i].
"""

import math

from mhb.figlib import figure


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))


def count(p):
    """The number of points of y^2 = x^3 - x over F_p, with the point at infinity."""
    n = 1
    for x in range(p):
        r = (x ** 3 - x) % p
        n += 1 if r == 0 else 2 if pow(r, (p - 1) // 2, p) == 1 else 0
    return n


PRIMES = [p for p in range(5, 200) if is_prime(p) and p % 4 == 1]
assert len(PRIMES) == 21
AB = {}
for p in PRIMES:
    sols = {(A, abs(B)) for A in range(-15, 16) for B in range(-15, 16)
            if A * A + B * B == p and B % 2 == 0 and (A + B) % 4 == 1}
    assert len(sols) == 1
    AB[p] = sols.pop()
    assert count(p) == p + 1 - 2 * AB[p][0]
DOTS = [complex(A, s * B) for A, B in AB.values() for s in (1, -1)]
assert len(DOTS) == 42 and len(set(DOTS)) == 42
assert AB[5] == (-1, 2) and AB[13] == (3, 2) and AB[197] == (-1, 14)


def in_coset(z):
    """Whether z - 1 is a multiple of 2 + 2i in Z[i]."""
    w = (z - 1) / (2 + 2j)
    return abs(w.real - round(w.real)) < 1e-9 and abs(w.imag - round(w.imag)) < 1e-9


W = 14.8
assert all(in_coset(z) for z in DOTS)
GREY = [complex(x, y) for x in range(-15, 16) for y in range(-15, 16)
        if abs(x) <= W and abs(y) <= W and in_coset(complex(x, y)) and complex(x, y) not in DOTS]

ALT = ("A square window of the plane with a sparse grid of small grey dots. 42 larger dots, placed symmetrically "
       "about the real axis, lie among the grey dots. Three circles about 0, of radius sqrt(5), sqrt(13) and "
       "sqrt(197), pass through the dots for those primes.")


@figure("t4-cmul-gaussian", size=(3.6, 3.6), alt=ALT)
def gaussian(c):
    c.view(-W - 0.5, W + 0.5, -W - 0.5, W + 0.5)
    c.path([(-W, 0), (W, 0)], color="light", width=0.4)
    c.path([(0, -W), (0, W)], color="light", width=0.4)
    for p in (5, 13, 197):
        c.circle((0, 0), math.sqrt(p), color="muted", width=0.5, dash="dashed")
    for z in GREY:
        c.point((z.real, z.imag), color="muted", r=0.7)
    for z in DOTS:
        c.point((z.real, z.imag), color="series1", r=1.6)
    for p in (5, 13, 197):
        A, B = AB[p]
        c.label((A, B), f"{A} + {B}i".replace("+ -", "- "), pos="auto", size="small")

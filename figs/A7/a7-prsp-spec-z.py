"""A7, Chapter 1, fig:prsp-spec-z. Spec Z as a line of closed points with a generic point over all of it.

The program checks that the dots are the first six primes and that the marked points are the primes that divide 12,
the points where 12 vanishes.
"""

from mhb.figlib import WIDE, figure, tint


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


PRIMES = [p for p in range(2, 14) if is_prime(p)]
assert PRIMES == [2, 3, 5, 7, 11, 13]
ZERO12 = [p for p in PRIMES if 12 % p == 0]
assert ZERO12 == [2, 3]

ALT = ("A horizontal line with dots for the primes 2, 3, 5, 7, 11 and 13, and a wide light band along the whole line, "
       "labeled (0), the generic point. The dots at 2 and 3 have rings around them, marked as the zeros of 12.")

COL = "accent"


@figure("a7-prsp-spec-z", size=(WIDE, 1.1), alt=ALT)
def spec_z(c):
    xs = [0.5 + 0.75 * i for i in range(len(PRIMES))]
    c.path([(0.0, 0.0), (5.0, 0.0)], color=tint(COL, 0.8), width=9, layer=1)
    c.segment((0.0, 0.0), (5.0, 0.0), color=tint(COL, 0.4), width=1.2)
    for p, x in zip(PRIMES, xs):
        c.point((x, 0.0), color=COL)
        c.label((x, -0.12), f"({p})", pos="below", size="footnotesize")
        if p in ZERO12:
            c.circle((x, 0.0), 0.13, color=COL, width=0.7)
    c.label((5.0, 0.0), "(0)", pos="right", size="footnotesize")
    c.text((0.875, 0.35), "zeros of 12", size="footnotesize")

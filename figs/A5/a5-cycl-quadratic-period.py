"""A5, Chapter 7, fig:cycl-quadratic-period. The thirteenth roots of unity split into squares and non-squares.

zeta = exp(2 pi i/13). The squares modulo 13 are 1, 3, 4, 9, 10, 12, drawn dark, and the non-squares 2, 5, 6, 7,
8, 11, drawn light. Since -1 = 12 is a square, each set is closed under a -> -a, so both sums are real. They are
the roots (-1 +- sqrt 13)/2 of x^2 + x - 3, marked on the real axis. The program checks the squares, the sums and
the quadratic.
"""

import cmath
import math

from mhb.figlib import figure

P = 13
SQ = sorted({a * a % P for a in range(1, P)})
assert SQ == [1, 3, 4, 9, 10, 12]
NON = [a for a in range(1, P) if a not in SQ]
Z = [cmath.exp(2j * math.pi * a / P) for a in range(P)]
E0, E1 = sum(Z[a] for a in SQ), sum(Z[a] for a in NON)
assert abs(E0.imag) < 1e-12 and abs(E1.imag) < 1e-12
assert abs(E0.real - (-1 + math.sqrt(13)) / 2) < 1e-12 and abs(E1.real - (-1 - math.sqrt(13)) / 2) < 1e-12
assert abs((E0 - E1) ** 2 - 13) < 1e-12 and abs(E0 * E1 + 3) < 1e-12

ALT = ("A unit circle with twelve dots, the thirteenth roots of unity other than 1. The six at exponents 1, 3, 4, "
       "9, 10 and 12 are dark red, the six at exponents 2, 5, 6, 7, 8 and 11 grey. Both sets are symmetric about "
       "the real axis. On the real axis, a red point at about 1.30 marks the sum of the dark roots, minus 1 plus "
       "root 13 over 2, and a grey point at about minus 2.30 the sum of the grey roots, minus 1 minus root 13 over "
       "2.")


@figure("a5-cycl-quadratic-period", size=(4.6, 2.5), alt=ALT)
def period(c):
    c.segment((-2.7, 0), (1.9, 0), color="muted", width=0.4)
    c.circle((0, 0), 1.0, color="muted", width=0.5)
    c.point((1, 0), hollow=True, color="muted", r=1.4)
    for a in range(1, P):
        p = (Z[a].real, Z[a].imag)
        dark = a in SQ
        c.point(p, color="accent" if dark else "muted", r=2.1)
        c.label(p, str(a), pos=math.degrees(2 * math.pi * a / P), size="scriptsize",
                color="accent" if dark else "muted")
    c.point((E0.real, 0), r"\tfrac{-1 + \sqrt{13}}{2}", pos="above right", color="accent", r=2.4,
            size="footnotesize")
    c.point((E1.real, 0), r"\tfrac{-1 - \sqrt{13}}{2}", pos="above", color="muted", r=2.4, size="footnotesize")
    c.view(-2.8, 2.3, -1.3, 1.3)

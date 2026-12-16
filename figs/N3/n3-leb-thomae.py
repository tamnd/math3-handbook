"""N3, Chapter 13, fig:leb-thomae.

Thomae's function T(p/q) = 1/q on [0, 1], drawn at the fractions with q <= 20, and the upper sum for ten equal pieces.
On the closed piece [i/10, (i+1)/10] the supremum is 1/q for the smallest denominator q of a fraction in the piece.
The upper sum is 0.4567 and the lower sum is 0.

The method: the program finds the smallest q for each piece in exact rational arithmetic and checks the sum.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure

N = 10


def sup_on(i, n):
    q = 1
    while True:
        p = -(-i * q // n)
        if p * n <= (i + 1) * q:
            return Fraction(1, q)
        q += 1


SUPS = [sup_on(i, N) for i in range(N)]
U = sum(SUPS) / N
assert round(float(U), 4) == 0.4567
DOTS = [(p / q, 1 / q) for q in range(1, 21) for p in range(0, q + 1) if gcd(p, q) == 1]
ALT = ("Dots at the fractions of [0, 1] with denominator up to 20, each at the height 1 over its denominator: two "
       "dots at height 1 at the ends, one at height 1/2 in the middle, and many low dots. Over ten equal pieces, "
       "shaded bars reach the highest dot in each piece.")


@figure("n3-leb-thomae", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def thomae(a):
    a.axes(0, 1.05, 0, 1.1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1],
           xticklabels=[r"\tfrac12", "1"], yticklabels=[r"\tfrac12", "1"])
    for i, s in enumerate(SUPS):
        lo, hi = i / N, (i + 1) / N
        a.region([(lo, 0), (hi, 0), (hi, float(s)), (lo, float(s))], color="series2", edge="series2", width=0.4)
    for x, y in DOTS:
        a.point((x, y), r=0.9, color="series1")

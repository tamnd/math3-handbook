"""F14, Chapter 6, fig:rgpv-bracket. A crossing as a sum of two planar matchings.

The program checks the inverse and the second move with exact fractions: with s = A + A^{-1} e and e e = d e the product
of s and A^{-1} + A e is 1 for d = -A^2 - A^{-2}, and it is not 1 for d = 2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

from _braids14 import braid
from _strings14 import down, strand, turn


def product(x, y, d):
    """The product of x[0] + x[1] e and y[0] + y[1] e in the algebra of two strands."""
    return x[0] * y[0], x[0] * y[1] + x[1] * y[0] + d * x[1] * y[1]


for k in range(1, 11):
    A = Fraction(12 + k, 10)
    d = -A ** 2 - A ** -2
    assert product((A, 1 / A), (1 / A, A), d) == (1, 0)
    assert product((A, 1 / A), (1 / A, A), 2) != (1, 0)
    assert product((A, 1 / A), (A, 1 / A), d) == (A ** 2, 1 - A ** -4)   # the square of the example

ALT = ("An equation. On the left two strands cross, and the strand from the upper left to the lower right lies in front. "
       "On the right is A times two strands that go straight down, plus the inverse of A times the picture with one arc "
       "that joins the two upper points and one arc that joins the two lower points.")


@figure("f14-rgpv-bracket", size=(0.8 * FULL, 1.2), alt=ALT)
def bracket(a):
    top = 1.6
    low = braid(a, [1], 2, x0=0.0, top=top, dx=1.0, dy=1.2)
    mid = (top + low) / 2
    a.label((1.8, mid), "=", pos="center", size="small")
    a.label((2.7, mid), "A", pos="center", size="small")
    for x, y in ((3.2, 3.55), (4.2, 3.85)):
        strand(a, down([(x, top), (y, mid), (x, low)]))
    a.label((5.1, mid), "+", pos="center", size="small")
    a.label((6.0, mid), "A^{-1}", pos="center", size="small")
    strand(a, turn(6.7, 7.7, top, -0.55))
    strand(a, turn(6.7, 7.7, low, 0.55))

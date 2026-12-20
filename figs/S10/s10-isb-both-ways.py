"""S10, Chapter 4, fig:isb-both-ways. The move from -3 to 5 is +8, so 5 - (-3) = 8; the move from 5 to -3 is -8,
so -3 - 5 = -8. The two differences are opposites, and both have the size 8."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 0.42
A, B = 5, -3


@figure("s10-isb-both-ways", size=(FULL, 1.9), alt="A number line from -5 to 7 with dots at -3 and 5. An arrow +8 above the line goes from -3 to 5. A dashed arrow -8 below the line goes from 5 to -3.")
def both_ways(c):
    X = signed_line(c, -5, 7, unit=U)
    up = move(c, X, B, Fraction(A - B), rise=0.55)
    down = move(c, X, A, Fraction(B - A), y=-0.27, rise=0.55, below=True)  # under the numbers
    assert up == A and down == B and (A - B) == -(B - A) == 8
    dot(c, X, A)
    dot(c, X, B)

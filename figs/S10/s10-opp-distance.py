"""S10, Chapter 2, fig:opp-distance. Absolute value as a distance: -5 and 5 are both 5 units from 0, and -2.5 is
2.5 units from 0."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_opp import from_zero

U = 0.45
H = Fraction(-5, 2)


@figure("s10-opp-distance", size=(FULL, 1.9), alt="A number line from -6 to 6 with dots at -5, -2.5 and 5. Braces under the line show the absolute value of -5 is 5 and of 5 is 5; a brace above shows the absolute value of -2.5 is 2.5.")
def distance(c):
    X = signed_line(c, -6, 6, unit=U)
    for v in (-5, H, 5):
        dot(c, X, v)
    from_zero(c, X, -5, label=r"\lvert -5 \rvert = 5", depth=0.45)
    from_zero(c, X, 5, label=r"\lvert 5 \rvert = 5", depth=0.45)
    from_zero(c, X, H, label=r"\lvert -2.5 \rvert = 2.5", up=True, depth=0.22)

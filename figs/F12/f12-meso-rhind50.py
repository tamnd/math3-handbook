"""F12, Chapter 2, fig:meso-rhind50. Problem 50 of the Rhind papyrus (Peet 1923, p. 90): a circle of diameter 9 is
given the area of the square of side 8, that is, 9 less one ninth. The circle and the square have one center. The
program checks the implied value 256/81 of pi and its relative error of 0.60 percent."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

D = 9
S = D - Fraction(D, 9)
assert S == 8 and S * S == 64
PI = 4 * S * S / (D * D)
assert PI == Fraction(256, 81)
assert round(100 * (float(PI) - math.pi) / math.pi, 2) == 0.60
assert round(math.pi * D * D / 4, 2) == 63.62

ALT = ("A square of side 9 with a grid of unit cells. A circle of diameter 9 touches the four sides of this square. A "
       "square of side 8 with the same center lies over the circle: its corners stick out of the circle, and the "
       "circle bulges out past the middle of each side of the square.")


@figure("f12-meso-rhind50", size=(2.6, 2.6), aspect="equal", alt=ALT)
def draw(c):
    r = D / 2
    c.grid(-r, r, -r, r, step=1.0)
    c.polygon([(-r, -r), (r, -r), (r, r), (-r, r)], color="muted", width=style.CONSTR)
    c.circle((0, 0), r, color="accent", width=style.CURVE)
    h = float(S) / 2
    c.polygon([(-h, -h), (h, -h), (h, h), (-h, h)], color="ink", width=style.VECTOR)
    c.brace((r, -r - 0.3), (-r, -r - 0.3), "d = 9", amplitude=5)
    c.brace((-r - 0.3, -h), (-r - 0.3, h), "8", amplitude=5)

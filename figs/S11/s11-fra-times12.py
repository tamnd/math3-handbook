"""S11, Chapter 8, fig:fra-times12. Multiply each term of x/3 + x/4 = 7 by 12. Every term changes, also the 7 on the right."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_fra import times_rows
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402


ALT = ("The equation x over 3 plus x over 4 equals 7, and under it the equation 4x plus 3x equals 84. Three arrows "
       "marked times 12 go down, from each term to the term below it.")


@figure("s11-fra-times12", alt=ALT)
def tikz(_canvas) -> str:
    assert 12 * Fraction(1, 3) == 4 and 12 * Fraction(1, 4) == 3 and 12 * 7 == 84
    return times_rows(["\\frac{x}{3}", "+", "\\frac{x}{4}", "=", "7"], ["4x", "+", "3x", "=", "84"], "\\times 12")

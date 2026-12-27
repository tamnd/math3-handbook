"""S11, Chapter 8, fig:fra-times10. Multiply each term of 0.4x + 1.5 = 3.1 by 10. Every decimal becomes a whole number."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_fra import times_rows
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402


ALT = ("The equation 0.4x plus 1.5 equals 3.1, and under it the equation 4x plus 15 equals 31. Three arrows marked "
       "times 10 go down, from each term to the term below it.")


@figure("s11-fra-times10", alt=ALT)
def tikz(_canvas) -> str:
    for d, w in (("0.4", 4), ("1.5", 15), ("3.1", 31)):
        assert Fraction(d) * 10 == w
    return times_rows(["0.4x", "+", "1.5", "=", "3.1"], ["4x", "+", "15", "=", "31"], "\\times 10")

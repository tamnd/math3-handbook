"""S11, Chapter 8, fig:fra-times12. Multiply each term of x/3 + x/4 = 7 by 12. Every term changes, also the 7 on the right."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_fra import times_rows
from fractions import Fraction


def tikz() -> str:
    assert 12 * Fraction(1, 3) == 4 and 12 * Fraction(1, 4) == 3 and 12 * 7 == 84
    return times_rows(["\\frac{x}{3}", "+", "\\frac{x}{4}", "=", "7"], ["4x", "+", "3x", "=", "84"], "\\times 12")

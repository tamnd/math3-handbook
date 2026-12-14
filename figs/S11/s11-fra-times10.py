"""S11, Chapter 8, fig:fra-times10. Multiply each term of 0.4x + 1.5 = 3.1 by 10. Every decimal becomes a whole number."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_fra import times_rows
from fractions import Fraction


def tikz() -> str:
    for d, w in (("0.4", 4), ("1.5", 15), ("3.1", 31)):
        assert Fraction(d) * 10 == w
    return times_rows(["0.4x", "+", "1.5", "=", "3.1"], ["4x", "+", "15", "=", "31"], "\\times 10")

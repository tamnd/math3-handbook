"""S11, Chapter 6, fig:und-opening. The puzzle "I think of a number, double it and take away 3, and I get 11".
(a) Forward: ? goes in, 2 * ? is on the belt, 11 comes out. (b) Back, in the reverse order: 11 + 3 = 14 on the
belt, 14 / 2 = 7 out. (c) The same work in one line. The number 7 is computed from 11 and checked forward."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_und import *

from mhb.figlib import figure  # noqa: E402

A, B, R = 2, -3, 11


ALT = ("(a), forward: a question mark goes into the machine times 2, then into the machine minus 3, and 11 comes "
       "out. (b), back, from right to left: 11 goes into the machine plus 3, then 14 into the machine divided by "
       "2, and 7 comes out. (c), the work: 11 plus 3 equals 14, and 14 divided by 2 equals 7.")


@figure("s11-und-opening", alt=ALT)
def tikz(_canvas) -> str:
    mid = R - B
    x = mid // A
    assert mid % A == 0 and A * x + B == R and (mid, x) == (14, 7)
    return three_rows(["\\times 2", "-\\,3"], ["+\\,3", "\\div 2"], "?", "", f"{R}", f"{mid}", f"{x}",
                      f"${R} + 3 = {mid}, \\quad {mid} \\div 2 = {x}$")

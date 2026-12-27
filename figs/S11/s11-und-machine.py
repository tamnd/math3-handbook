"""S11, Chapter 6, fig:und-machine. The equation 3x + 5 = 20 as machines. (a) Forward: x goes in, 3x is on the
belt, 3x + 5 = 20 comes out. (b) Back, the last step undone first: 20 - 5 = 15 on the belt, 15 / 3 = 5 out.
(c) The same work in one line. The answer 5 is computed and checked forward: 3 * 5 + 5 = 20."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_und import *

from mhb.figlib import figure  # noqa: E402

A, B, C = 3, 5, 20


ALT = ("(a), forward: x goes into the machine times 3, then 3x into the machine plus 5, and 20 comes out. (b), "
       "back, from right to left: 20 goes into the machine minus 5, then 15 into the machine divided by 3, and 5 "
       "comes out. (c), the work: x equals the bracket 20 minus 5, divided by 3, equals 15 divided by 3 equals 5.")


@figure("s11-und-machine", alt=ALT)
def tikz(_canvas) -> str:
    mid = C - B
    x = mid // A
    assert mid % A == 0 and A * x + B == C and (mid, x) == (15, 5)
    return three_rows(["\\times 3", "+\\,5"], ["-\\,5", "\\div 3"], "x", "3x", f"{C}", f"{mid}", f"{x}",
                      f"$x = ({C} - {B}) \\div {A} = {mid} \\div {A} = {x}$")

"""S11, Chapter 6, fig:und-machine. The equation 3x + 5 = 20 as machines. (a) Forward: x goes in, 3x is on the
belt, 3x + 5 = 20 comes out. (b) Back, the last step undone first: 20 - 5 = 15 on the belt, 15 / 3 = 5 out.
(c) The same work in one line. The answer 5 is computed and checked forward: 3 * 5 + 5 = 20."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_und import *

A, B, C = 3, 5, 20


def tikz() -> str:
    mid = C - B
    x = mid // A
    assert mid % A == 0 and A * x + B == C and (mid, x) == (15, 5)
    return three_rows(["\\times 3", "+\\,5"], ["-\\,5", "\\div 3"], "x", "3x", f"{C}", f"{mid}", f"{x}",
                      f"$x = ({C} - {B}) \\div {A} = {mid} \\div {A} = {x}$")

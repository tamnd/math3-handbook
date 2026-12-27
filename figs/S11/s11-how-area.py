"""S11, Chapter 12, fig:how-area. The area model of 2(x + 3) = 2x + 6: a rectangle of height 2 and width x + 3 cut
into the parts 2x and 6. The width of the x part is not a whole number of units, because x is any number."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402


ALT = ("A rectangle of height 2 cut by an upright line into two parts. The left part has width x and area 2x, and "
       "the right part has width 3 and area 6. The whole width is marked x plus 3.")


@figure("s11-how-area", alt=ALT)
def tikz(_canvas) -> str:
    out = area(0, 0, [(2.6, "x"), (1.5, "3")], [(1.0, "2")], [["2x", "6"]], [["accent!22", "muted!30"]])
    out += span(0, 4.1, -0.35, "x + 3", above=False)
    return out

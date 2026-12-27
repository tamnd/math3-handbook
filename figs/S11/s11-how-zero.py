"""S11, Chapter 12, fig:how-zero. x + 1 = 4 has the solution set {3}. After both sides are multiplied by 0, the equation 0 = 0 holds
for every number: the step added all other numbers as solutions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U = -4, 6, 0.6


ALT = ("Two number lines from minus 4 to 6. The upper one, for x plus 1 equals 4, has one dot at 3. An arrow "
       "marked times 0 goes down to the lower one, for 0 times the bracket x plus 1 equals 0 times 4, where the "
       "whole line is marked.")


@figure("s11-how-zero", alt=ALT)
def tikz(_canvas) -> str:
    sol = [x for x in range(LO, HI + 1) if x + 1 == 4]
    assert sol == [3]
    out = numberline(LO, HI, 0, U)
    out += dot(nl_x(3, LO, U), 0, True)
    out += text(nl_x(HI, LO, U) + 0.8, 0, "$x + 1 = 4$", anchor="west")
    y = -1.4
    out += numberline(LO, HI, y, U)
    out += f"\\draw[accent, line width=2.2pt, {{Stealth[length=7pt]}}-{{Stealth[length=7pt]}}] ({nl_x(LO, LO, U) - 0.35:.2f},{y:.2f}) -- ({nl_x(HI, LO, U) + 0.35:.2f},{y:.2f});\n"
    out += text(nl_x(HI, LO, U) + 0.8, y, "$0 \\cdot (x + 1) = 0 \\cdot 4$", anchor="west")
    out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({nl_x(HI, LO, U) + 1.6:.2f},-0.35) -- ({nl_x(HI, LO, U) + 1.6:.2f},{y + 0.35:.2f}) node[midway, right, font=\\small] {{$\\times 0$}};\n"
    return out

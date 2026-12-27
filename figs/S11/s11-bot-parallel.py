"""S11, Chapter 7, fig:bot-parallel. The graphs of y = x + 2 and y = x + 5 are parallel: at every x the second
is 3 more (checked at the two marked places), so x + 2 = x + 5 has no solution."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.95, 0.3
X0, X1, Y0, Y1 = 0, 6, 0, 12


ALT = ("Two rising parallel lines on a grid for x from 0 to 6. The line y equals x plus 5 lies above the line y "
       "equals x plus 2. Upright arrows at x equal to 1 and at x equal to 4 show the gap between the lines, 3 each "
       "time.")


@figure("s11-bot-parallel", alt=ALT)
def tikz(_canvas) -> str:
    out = axes(X0, X1 + 0.4, Y0, Y1, SX, SY, ystep=1, ylabel_every=2)
    out += line(1, 5, X0, X1, Y0, Y1, SX, SY, style="ink", label="y = x + 5", at=2.0, pos="above left")
    out += line(1, 2, X0, X1, Y0, Y1, SX, SY, style="accent", label="y = x + 2", at=4.0, pos="below right")
    for x in (1, 4):
        assert (x + 5) - (x + 2) == 3
        out += f"\\draw[ink, line width={VECTOR}pt, {{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] ({x * SX:.2f},{(x + 2) * SY + 0.05:.2f}) -- ({x * SX:.2f},{(x + 5) * SY - 0.05:.2f});\n"
        out += f"\\node[ink, right, font=\\small] at ({x * SX:.2f},{(x + 3.5) * SY:.2f}) {{$3$}};\n"
    return out

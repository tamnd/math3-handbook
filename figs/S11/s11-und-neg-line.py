"""S11, Chapter 6, fig:und-neg-line. The equation x + 9 = 4 on a number line from -7 to 6. A jump of 9 to the right
from x lands on 4, so x is 9 to the left of 4. The answer x = 4 - 9 = -5 is computed and checked: -5 + 9 = 4."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

ADD, TOTAL, LO, HI, U = 9, 4, -7, 6, 0.6


ALT = ("A number line from minus 7 to 6 with a dot at minus 5, marked x, and a dot at 4. A curved arrow marked "
       "plus 9 goes above the line from minus 5 to 4, and a dashed arrow marked minus 9 goes back below the line "
       "from 4 to minus 5.")


@figure("s11-und-neg-line", alt=ALT)
def tikz(_canvas) -> str:
    x = TOTAL - ADD
    assert x + ADD == TOTAL and x == -5
    out = numberline(LO, HI, 0, U)
    a, b = nl_x(x, LO, U), nl_x(TOTAL, LO, U)
    out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({a:.2f},0.15) to[bend left=35] node[above] {{$+\\,{ADD}$}} ({b:.2f},0.15);\n"
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, -{{Stealth[length=5pt]}}] ({b:.2f},-0.55) to[bend left=35] node[below] {{$-\\,{ADD}$}} ({a:.2f},-0.55);\n"
    out += dot(a, 0, True) + dot(b, 0, True)
    out += text(a - 0.15, 0.4, "$x$", anchor="east")
    return out

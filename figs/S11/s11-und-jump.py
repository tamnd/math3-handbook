"""S11, Chapter 6, fig:und-jump. The equation x + 7 = 12 on a number line from 0 to 14. A jump of 7 to the right
from x lands on 12, so a jump of 7 to the left from 12 lands on x. The answer x = 12 - 7 = 5 is computed and
checked: 5 + 7 = 12."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

ADD, TOTAL, LO, HI, U = 7, 12, 0, 14, 0.6


def tikz() -> str:
    x = TOTAL - ADD
    assert x + ADD == TOTAL and LO <= x <= HI
    out = numberline(LO, HI, 0, U)
    a, b = nl_x(x, LO, U), nl_x(TOTAL, LO, U)
    out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({a:.2f},0.15) to[bend left=35] node[above] {{$+\\,{ADD}$}} ({b:.2f},0.15);\n"
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, -{{Stealth[length=5pt]}}] ({b:.2f},-0.55) to[bend left=35] node[below] {{$-\\,{ADD}$}} ({a:.2f},-0.55);\n"
    out += dot(a, 0, True) + dot(b, 0, True)
    out += text(a - 0.15, 0.4, "$x$", anchor="east")
    return out

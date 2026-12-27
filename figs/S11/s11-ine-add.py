"""S11, Chapter 10, fig:ine-add. Adding 3 to both sides of 2 < 5: each point moves 3 to the right, so the left point
stays on the left. The points are placed by nl_x from the numbers, and the program asserts 2 + 3 < 5 + 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U, X0 = -1, 10, 0.6, 2.6
A, B, C = 2, 5, 3


ALT = ("Two number lines from minus 1 to 10. The upper one, for 2 less than 5, has dots at 2 and 5. Two arrows "
       "marked plus 3 go down and to the right to the lower one, for 2 plus 3 less than 5 plus 3, with dots at 5 "
       "and 8.")


@figure("s11-ine-add", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    for y, (a, b), tex in ((0, (A, B), f"{A} < {B}"), (-1.6, (A + C, B + C), f"{A} + {C} < {B} + {C}")):
        out += text(0, y, f"${tex}$", anchor="west")
        out += numberline(LO, HI, y, U, x0=X0)
        out += dot(nl_x(a, LO, U, X0), y, True) + dot(nl_x(b, LO, U, X0), y, True)
    for p in (A, B):
        out += (f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({nl_x(p, LO, U, X0):.3f},-0.45) -- "
                f"({nl_x(p + C, LO, U, X0):.3f},-1.4);\n")
        out += text((nl_x(p, LO, U, X0) + nl_x(p + C, LO, U, X0)) / 2 + 0.25, -0.8, f"$+{C}$", size="\\small")
    assert A + C < B + C
    return out

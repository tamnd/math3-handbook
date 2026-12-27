"""S11, Chapter 12, fig:how-square. x = 3 has the solution set {3}; after squaring both sides, x^2 = 9 has the solution set {-3, 3}.
The step kept the solution 3 and added the solution -3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U = -5, 5, 0.6


ALT = ("Two number lines from minus 5 to 5. The upper one, for x equals 3, has one dot at 3. An arrow marked "
       "square goes down to the lower one, for x squared equals 9, which has dots at 3 and at minus 3; the dot at "
       "minus 3 has a circle around it and the word new.")


@figure("s11-how-square", alt=ALT)
def tikz(_canvas) -> str:
    s1 = [x for x in range(LO, HI + 1) if x == 3]
    s2 = [x for x in range(LO, HI + 1) if x * x == 9]
    assert s2 == [-3, 3]
    out = numberline(LO, HI, 0, U)
    for x in s1:
        out += dot(nl_x(x, LO, U), 0, True)
    out += text(nl_x(HI, LO, U) + 0.8, 0, "$x = 3$", anchor="west")
    y = -1.4
    out += numberline(LO, HI, y, U)
    for x in s2:
        out += dot(nl_x(x, LO, U), y, True)
    out += f"\\draw[accent, line width=1pt] ({nl_x(-3, LO, U):.2f},{y:.2f}) circle (0.2);\n"
    out += text(nl_x(-3, LO, U), y + 0.45, "new", color="accent", size="\\small")
    out += text(nl_x(HI, LO, U) + 0.8, y, "$x^2 = 9$", anchor="west")
    out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({nl_x(HI, LO, U) + 1.3:.2f},-0.35) -- ({nl_x(HI, LO, U) + 1.3:.2f},{y + 0.35:.2f}) node[midway, right, font=\\small] {{square}};\n"
    return out

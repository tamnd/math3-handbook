"""S11, Chapter 12, fig:how-divide. x^2 = 3x agrees at x = 0 and x = 3. After a division by x the new equation x = 3 agrees only at
x = 3: the division lost the solution 0."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [-2, -1, 0, 1, 2, 3, 4]


ALT = ("Two tables for x from minus 2 to 4. In the upper one the row of x squared reads 4, 1, 0, 1, 4, 9, 16 and "
       "the row of 3x reads minus 6, minus 3, 0, 3, 6, 9, 12; the columns of 0 and of 3 have a frame. In the lower "
       "one the row of x and a row of the number 3 agree only in the framed column of 3. At the side an arrow "
       "marked divided by x goes from x squared equals 3x to x equals 3.")


@figure("s11-how-divide", alt=ALT)
def tikz(_canvas) -> str:
    c1, v1 = value_table([("x^2", lambda x: x * x), ("3x", lambda x: 3 * x)], XS, mark_equal=True, colw=0.75, first=1.3)
    c2, v2 = value_table([("x", lambda x: x), ("3", lambda x: 3)], XS, mark_equal=True, colw=0.75, first=1.3, y=-2.3)
    assert [x for j, x in enumerate(XS) if v1[0][j] == v1[1][j]] == [0, 3]
    assert [x for j, x in enumerate(XS) if v2[0][j] == v2[1][j]] == [3]
    w = 1.3 + 0.75 * len(XS) + 0.3
    out = c1 + c2
    out += text(w, -0.83, "$x^2 = 3x$", anchor="west")
    out += text(w, -3.13, "$x = 3$", anchor="west")
    out += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({w + 0.4:.2f},-1.25) -- ({w + 0.4:.2f},-2.65) node[midway, right, font=\\small, ink] {{$\\div x$}};\n"
    return out

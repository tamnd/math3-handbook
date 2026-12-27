"""S11, Chapter 10, fig:ine-double-solve. The steps of 1 <= 2x + 3 < 9. Each line shows the numbers that the middle
part can be: first 2x + 3, then 2x, then x. The ends are computed by the moves (take away 3, divide by 2) and the
program asserts that the last line is -1 <= x < 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

LO, HI, U, X0 = -3, 10, 0.5, 3.4


ALT = ("Three number lines from minus 3 to 10, each with a thick segment that has a closed dot at the left end and "
       "an open dot at the right end. For 2x plus 3 the segment goes from 1 to 9. After the note take away 3 it "
       "goes from minus 2 to 6, for 2x. After the note divide by 2 it goes from minus 1 to 3, for x.")


@figure("s11-ine-double-solve", alt=ALT)
def tikz(_canvas) -> str:
    a, b = 1, 9
    steps = [(f"{a} \\le 2x + 3 < {b}", a, b)]
    a, b = a - 3, b - 3
    steps.append((f"{a} \\le 2x < {b}", a, b))
    a, b = Fraction(a, 2), Fraction(b, 2)
    steps.append((f"{num(a)} \\le x < {num(b)}", a, b))
    assert (a, b) == (-1, 3)
    out = ""
    for i, (tex, p, q) in enumerate(steps):
        y = -i * 1.2
        out += text(0, y, f"${tex}$", anchor="west")
        out += numberline(LO, HI, y, U, x0=X0) + segment(LO, HI, float(p), float(q), True, False, y, U, X0)
    out += text(X0 + 7.2, -0.55, "take away $3$", anchor="west", size="\\small", color="muted")
    out += text(X0 + 7.2, -1.75, "divide by $2$", anchor="west", size="\\small", color="muted")
    return out

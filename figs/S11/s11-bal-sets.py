"""S11, Chapter 5, fig:bal-sets. Four solution sets on number lines from -5 to 5: x + 2 = 5 gives {3}; x^2 = 9
gives {-3, 3}; x + 1 = x gives the empty set; x + x = 2x holds for every number, so the whole line is marked. The
sets are found by testing every quarter from -5 to 5 with exact fractions, and the program checks the counts
1, 2, 0 and all."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

LO, HI, U = -5, 5, 0.55
EQS = [("x + 2 = 5", lambda x: x + 2 == 5, "\\{3\\}"),
       ("x^2 = 9", lambda x: x * x == 9, "\\{-3, 3\\}"),
       ("x + 1 = x", lambda x: x + 1 == x, "\\{\\ \\}"),
       ("x + x = 2x", lambda x: x + x == 2 * x, "\\text{every number}")]


ALT = ("Four number lines from minus 5 to 5, one under the other. For x plus 2 equals 5 there is a dot at 3. For x "
       "squared equals 9 there are dots at minus 3 and 3. For x plus 1 equals x there is no dot, and the set is "
       "written as empty braces. For x plus x equals 2x the whole line is marked, with the words every number.")


@figure("s11-bal-sets", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    tests = [Fraction(k, 4) for k in range(4 * LO, 4 * HI + 1)]
    for i, (tex, f, setx) in enumerate(EQS):
        y = -i * 1.25
        sols = [t for t in tests if f(t)]
        x0 = 0.0
        out += text(-0.6, y, f"${tex}$", anchor="east")
        out += numberline(LO, HI, y, U, x0=x0)
        if len(sols) == len(tests):
            out += f"\\draw[accent, line width={CURVE * 2}pt, {{Stealth[length=7pt]}}-{{Stealth[length=7pt]}}] ({nl_x(LO, LO, U) - 0.35:.2f},{y:.2f}) -- ({nl_x(HI, LO, U) + 0.35:.2f},{y:.2f});\n"
        else:
            for s in sols:
                out += dot(nl_x(float(s), LO, U), y, True)
        out += text(nl_x(HI, LO, U) + 0.7, y, f"${setx}$", anchor="west")
    assert [len([t for t in tests if f(t)]) for _, f, _ in EQS[:3]] == [1, 2, 0]
    return out

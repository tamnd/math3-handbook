"""S11, Chapter 9, fig:wor-twice. Sam has twice as much money as Tia. When Sam gives Tia 10 euros, they have the same.
Panel (a) is before, panel (b) after. The bars are drawn to scale with Tia's money t = 20; the program asserts
2t - 10 = t + 10."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_wor import *

from mhb.figlib import figure  # noqa: E402

GIVE = 10
T = 2 * GIVE
S = 0.13
NAMEW = 0.9


ALT = ("Left, (a), before: the bar of Sam is two parts t, and the bar of Tia is one part t. Right, (b), Sam gives "
       "10: the bar of Sam is t and 10 with a dashed empty piece at the end, and an arrow goes from this piece to "
       "a new part 10 at the end of the bar of Tia; both bars are now t and 10.")


@figure("s11-wor-twice", alt=ALT)
def tikz(_canvas) -> str:
    assert 2 * T - GIVE == T + GIVE
    a = ""
    c, end = bar(NAMEW, 0.9, [(T, "t", "x"), (T, "t", "x")], scale=S)
    a += c + rowlabel(NAMEW, 0.9, "Sam")
    c, _ = bar(NAMEW, 0, [(T, "t", "x")], scale=S)
    a += c + rowlabel(NAMEW, 0, "Tia")
    wa = end
    b = ""
    c, endb = bar(NAMEW, 0.9, [(T, "t", "x"), (GIVE, "10", "n"), (GIVE, "", "e")], scale=S)
    b += c + rowlabel(NAMEW, 0.9, "Sam")
    c, _ = bar(NAMEW, 0, [(T, "t", "x"), (GIVE, "10", "n")], scale=S)
    b += c + rowlabel(NAMEW, 0, "Tia")
    x0 = NAMEW + (T + 1.5 * GIVE) * S
    x1 = NAMEW + (T + 0.5 * GIVE) * S
    b += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({x0:.3f},0.88) to[bend left=35] ({x1:.3f},0.62);\n"
    return panels([(a, wa, "before"), (b, endb, f"Sam gives ${GIVE}$")], gap=1.2, ycap=-0.2)

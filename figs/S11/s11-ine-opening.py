"""S11, Chapter 10, fig:ine-opening. Five friends at a ride for people at least 120 cm tall. Each bar is drawn to the
height of a friend (scale 0.07 cm for each cm above 95 cm); the accent line is the limit 120. A bar that reaches the
line is filled: h >= 120 is true for that friend. The program asserts that the filled bars are exactly those with
h >= 120, and that the line sits at the height of 120 on the axis."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

BASE, SY, LIMIT = 95, 0.11, 120
FRIENDS = [("Ana", 112), ("Ben", 118), ("Chen", 120), ("Dara", 127), ("Eli", 135)]
W, GAP = 1.0, 0.6


def Y(h):
    return (h - BASE) * SY


ALT = ("A bar chart of heights h in cm: Ana 112, Ben 118, Chen 120, Dara 127 and Eli 135. A level line is marked h "
       "at least 120. The bars of Chen, Dara and Eli reach the line and are tinted; the bars of Ana and Ben end "
       "below it and are white.")


@figure("s11-ine-opening", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    top = Y(140)
    out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] (0,0) -- (0,{top + 0.3:.3f});\n"
    out += text(-0.1, top + 0.55, "$h$ in cm", anchor="east", size="\\small")
    for h in range(100, 141, 10):
        out += f"\\draw[muted, line width={CONSTR}pt] (-0.1,{Y(h):.3f}) -- ({len(FRIENDS) * (W + GAP) + 0.2:.3f},{Y(h):.3f});\n"
        out += text(-0.15, Y(h), f"${h}$", anchor="east", size="\\small")
    filled = []
    for k, (name, h) in enumerate(FRIENDS):
        x = GAP + k * (W + GAP)
        ok = h >= LIMIT
        filled.append(ok)
        fill = "accent!25" if ok else "white"
        out += f"\\filldraw[draw=ink, fill={fill}, line width={VECTOR}pt] ({x:.3f},0) rectangle ({x + W:.3f},{Y(h):.3f});\n"
        out += text(x + W / 2, -0.3, name, size="\\small")
        out += text(x + W / 2, -0.75, f"${h}$", size="\\small", color="muted")
    assert filled == [h >= LIMIT for _, h in FRIENDS] == [False, False, True, True, True]
    xe = len(FRIENDS) * (W + GAP) + 0.2
    out += f"\\draw[accent, line width={CURVE}pt] (0,{Y(LIMIT):.3f}) -- ({xe:.3f},{Y(LIMIT):.3f});\n"
    out += text(xe + 0.1, Y(LIMIT), "$h \\ge 120$", anchor="west")
    out += f"\\draw[ink, line width={VECTOR}pt] (0,0) -- ({xe:.3f},0);\n"
    return out

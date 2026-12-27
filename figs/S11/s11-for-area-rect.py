"""S11, Chapter 11, fig:for-area-rect. A carpet of area A = 24 squares and length l = 6. The program checks that the
width w = A / l = 4 fills the rectangle exactly: 4 rows of 6 squares."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, L, S = 24, 6, 0.45


ALT = ("A rectangle cut into 4 rows of 6 squares. Its length above is marked l equals 6, and its width at the side "
       "is marked w with a question mark. Beside it stands A equals 24, and w equals A over l, which is 24 over 6, "
       "equals 4.")


@figure("s11-for-area-rect", alt=ALT)
def tikz(_canvas) -> str:
    W = A // L
    assert L * W == A and W == 4
    out = f"\\fill[accent!15] (0,0) rectangle ({L * S:.2f},{W * S:.2f});\n"
    out += f"\\draw[muted, line width={CONSTR}pt, step={S}] (0,0) grid ({L * S:.2f},{W * S:.2f});\n"
    out += f"\\draw[ink, line width={VECTOR}pt] (0,0) rectangle ({L * S:.2f},{W * S:.2f});\n"
    out += span(0, L * S, W * S + 0.3, f"l = {L}")
    out += f"\\draw[accent, line width={VECTOR}pt, {{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] (-0.35,0) -- (-0.35,{W * S:.2f});\n"
    out += text(-0.5, W * S / 2, "$w = ?$", anchor="east", color="accent")
    out += text(L * S + 0.4, W * S / 2 + 0.3, f"$A = {A}$", anchor="west")
    out += text(L * S + 0.4, W * S / 2 - 0.3, f"$w = \\frac{{A}}{{l}} = \\frac{{{A}}}{{{L}}} = {W}$", anchor="west")
    return out

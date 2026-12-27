"""S11, Chapter 11, fig:for-rectangle. A rectangle with length l = 5 and width w = 3 on a grid of unit squares. The
program checks the two formulas: P = 2l + 2w = 16 (the fence) and A = lw = 15 (the squares of the grid)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

L, W, S = 5, 3, 0.55


ALT = ("A rectangle of 3 rows of 5 squares with a thick edge. Its length is marked l equals 5 and its width w "
       "equals 3. Beside it stand two formulas: P equals 2l plus 2w equals 16, and A equals l times w equals 15.")


@figure("s11-for-rectangle", alt=ALT)
def tikz(_canvas) -> str:
    P, A = 2 * L + 2 * W, L * W
    assert (P, A) == (16, 15)
    out = f"\\fill[accent!15] (0,0) rectangle ({L * S:.2f},{W * S:.2f});\n"
    out += f"\\draw[muted, line width={CONSTR}pt, step={S}] (0,0) grid ({L * S:.2f},{W * S:.2f});\n"
    out += f"\\draw[accent, line width={CURVE}pt] (0,0) rectangle ({L * S:.2f},{W * S:.2f});\n"
    out += span(0, L * S, -0.35, f"l = {L}", above=False)
    out += f"\\draw[ink, line width={CONSTR}pt, {{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] ({L * S + 0.35:.2f},0) -- ({L * S + 0.35:.2f},{W * S:.2f});\n"
    out += text(L * S + 0.5, W * S / 2, f"$w = {W}$", anchor="west")
    out += text(L * S + 2.0, W * S - 0.1, f"$P = 2l + 2w = {P}$", anchor="west")
    out += text(L * S + 2.0, 0.3, f"$A = lw = {A}$", anchor="west")
    return out

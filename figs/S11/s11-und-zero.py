"""S11, Chapter 6, fig:und-zero. Multiplying by 0 cannot be undone. The numbers 1, 2, 3 and 4 all go to 0 (each
product is computed and asserted to be 0), so from 0 there is no way back to the start."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

STARTS = [1, 2, 3, 4]


def tikz() -> str:
    assert all(s * 0 == 0 for s in STARTS)
    out = f"\\node[draw=ink, fill=accent!20, circle, minimum size=0.8cm, line width={VECTOR}pt] (z) at (4,0) {{$0$}};\n"
    for i, s in enumerate(STARTS):
        y = 1.5 - i * 1.0
        out += f"\\node[draw=ink, fill=muted!20, circle, minimum size=0.7cm, line width={VECTOR}pt] (s{i}) at (0,{y:.2f}) {{${s}$}};\n"
        out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] (s{i}) -- (z);\n"
    out += text(2.0, 2.15, "$\\times 0$")
    out += text(5.0, 0, "$\\div 0$ ?", anchor="west", color="muted")
    return out

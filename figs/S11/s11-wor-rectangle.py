"""S11, Chapter 9, fig:wor-rectangle. A rectangle is 4 cm longer than it is wide, and its perimeter is 40 cm. The program solves
2w + 2(w + 4) = 40, asserts the perimeter, and draws the rectangle to scale (0.3 cm for each cm)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

MORE, PER = 4, 40
W = (PER - 2 * MORE) // 4
S = 0.3


def tikz() -> str:
    L = W + MORE
    assert 2 * W + 2 * L == PER
    out = f"\\filldraw[draw=ink, fill=accent!15, line width={VECTOR}pt] (0,0) rectangle ({L * S:.2f},{W * S:.2f});\n"
    out += span(0, L * S, -0.35, f"w + 4 = {L}", above=False)
    out += f"\\node[ink, left] at (-0.1,{W * S / 2:.2f}) {{$w = {W}$}};\n"
    out += text(L * S / 2, W * S / 2, f"perimeter ${PER}$ cm", size="\\small")
    return out

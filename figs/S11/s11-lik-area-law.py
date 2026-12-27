"""S11, Chapter 3, fig:lik-area-law. The distributive law by area: a rectangle of height a and width b + c is cut
into two rectangles of areas ab and ac. Drawn on a grid with a = 2, b = 4, c = 3, so the cells can be counted:
2 * 7 = 14 = 8 + 6 (asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, C = 2, 4, 3
S = 0.6


ALT = ("A rectangle of height a with two rows of small squares, cut by a thick upright line. The left part has "
       "width b, 4 squares in each row, and is marked ab. The right part has width c, 3 squares in each row, and "
       "is marked ac. The whole width is b plus c.")


@figure("s11-lik-area-law", alt=ALT)
def tikz(_canvas) -> str:
    assert A * (B + C) == A * B + A * C == 14
    out = area(0, 0, [(B * S, "b"), (C * S, "c")], [(A * S, "a")], None, [["accent!20", "muted!25"]])
    out += f"\\draw[muted, line width={CONSTR}pt, step={S}] (0,0) grid ({(B + C) * S:.2f},{A * S:.2f});\n"
    out += f"\\draw[ink, line width={VECTOR}pt] (0,0) rectangle ({(B + C) * S:.2f},{A * S:.2f});\n"
    out += f"\\draw[accent, line width={CURVE}pt] ({B * S:.2f},0) -- ({B * S:.2f},{A * S:.2f});\n"
    out += f"\\node[ink, fill=white, inner sep=1pt] at ({B * S / 2:.2f},{A * S / 2:.2f}) {{$ab$}};\n"
    out += f"\\node[ink, fill=white, inner sep=1pt] at ({(B + C / 2) * S:.2f},{A * S / 2:.2f}) {{$ac$}};\n"
    out += span(0, (B + C) * S, -0.35, "b + c", above=False)
    return out

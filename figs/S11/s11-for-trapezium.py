"""S11, Chapter 11, fig:for-trapezium. A trapezium with parallel sides a = 4 and b = 8 and height h = 3, drawn to
scale. The program checks the area A = (a + b) h / 2 = 18."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A_, B_, H, S = 4, 8, 3, 0.5


ALT = ("A trapezium with the short parallel side a at the top and the long parallel side b at the bottom. A dashed "
       "upright line from the left end of a to b shows the height h.")


@figure("s11-for-trapezium", alt=ALT)
def tikz(_canvas) -> str:
    assert (A_ + B_) * H / 2 == 18
    off = (B_ - A_) / 2 * S
    out = f"\\filldraw[draw=ink, fill=accent!15, line width={VECTOR}pt] (0,0) -- ({B_ * S:.2f},0) -- ({off + A_ * S:.2f},{H * S:.2f}) -- ({off:.2f},{H * S:.2f}) -- cycle;\n"
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] ({off:.2f},0) -- ({off:.2f},{H * S:.2f});\n"
    out += text(off + 0.12, H * S / 2, "$h$", anchor="west")
    out += span(off, off + A_ * S, H * S + 0.3, "a")
    out += span(0, B_ * S, -0.35, "b", above=False)
    return out

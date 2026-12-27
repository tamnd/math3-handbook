"""S11, Chapter 8, fig:fra-ratios. Rectangles of 2 by 3, 4 by 6 and 6 by 9 have the same shape. Their corners lie on one line from
the origin, because 2/3 = 4/6 = 6/9."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

RECTS = [(3, 2), (6, 4), (9, 6)]
S = 0.45


ALT = ("Three rectangles, one inside the other, with the same lower left corner: 3 wide and 2 high, 6 wide and 4 "
       "high, 9 wide and 6 high. A dashed line from that corner passes through the opposite corners of all three. "
       "The fractions 2 over 3, 4 over 6 and 6 over 9 stand beside these corners.")


@figure("s11-fra-ratios", alt=ALT)
def tikz(_canvas) -> str:
    assert len({Fraction(h, w) for w, h in RECTS}) == 1
    out = ""
    for (w, h), fill in zip(reversed(RECTS), ("muted!15", "muted!30", "accent!22")):
        out += f"\\filldraw[draw=ink, fill={fill}, line width={VECTOR}pt] (0,0) rectangle ({w * S:.2f},{h * S:.2f});\n"
    for w, h in RECTS:
        out += dot(w * S, h * S, True, r=0.06)
        out += text(w * S + 0.1, h * S - 0.1, f"$\\tfrac{{{h}}}{{{w}}}$", anchor="north west")
    W, H = RECTS[-1]
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] (0,0) -- ({W * S * 1.12:.2f},{H * S * 1.12:.2f});\n"
    out += f"\\draw[ink, line width={CONSTR}pt] (0,0) -- ({W * S + 0.3:.2f},0) (0,0) -- (0,{H * S + 0.3:.2f});\n"
    for w, h in RECTS:
        out += text(w * S, -0.08, f"${w}$", anchor="north", size="\\small")
        out += text(-0.08, h * S, f"${h}$", anchor="east", size="\\small")
    return out

"""S11, Chapter 3, fig:lik-factor-area. Taking out a factor is the area model read backwards: (a) two parts of
areas 4x and 12 with height 4 and unknown widths; (b) the widths are 4x / 4 = x and 12 / 4 = 3, so
4x + 12 = 4(x + 3)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

K, B = 4, 3
U = 0.4
XL = 2.3


ALT = ("Two rectangles of height 4, each cut into a part of area 4x and a part of area 12. Left, (a), area 4x plus "
       "12: the two widths are marked with question marks. Right, (b), 4 times the bracket x plus 3: the widths "
       "are x and 3.")


@figure("s11-lik-factor-area", alt=ALT)
def tikz(_canvas) -> str:
    assert (K * B) // K == B
    fills = [["accent!20", "muted!25"]]
    a = area(0.4, 0, [(XL, "?"), (B * U, "?")], [(K * U, f"{K}")], [[f"{K}x", f"{K * B}"]], fills)
    b = area(0.4, 0, [(XL, "x"), (B * U, f"{B}")], [(K * U, f"{K}")], [[f"{K}x", f"{K * B}"]], fills)
    w = 0.4 + XL + B * U
    return panels([(a, w, f"area ${K}x + {K * B}$"), (b, w, f"${K}(x + {B})$")], gap=1.2, ycap=-0.2)

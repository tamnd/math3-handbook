"""S11, Chapter 3, fig:lik-x-plus-x. (a) two x tiles side by side, x + x = 2x; (b) the square x^2 with sides x and x. For x = 3 the
values are 6 and 9 (computed and checked to differ)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

X = 3


ALT = ("Left, (a), x plus x equals 2x: two long narrow tiles x side by side. Right, (b), x times x equals x "
       "squared: a large square with the side x.")


@figure("s11-lik-x-plus-x", alt=ALT)
def tikz(_canvas) -> str:
    assert 2 * X != X * X
    a, wa, _ = tiles(0, 0, ["x", "x"], gap=0.0)
    b, wb, _ = tile(0, 0, "xx")
    b += text(-0.12, TX / 2, "$x$", anchor="east") + text(TX / 2, TX + 0.08, "$x$", anchor="south")
    return panels([(a, wa, "$x + x = 2x$"), (b, wb, "$x \\cdot x = x^2$")], gap=2.0, ycap=-0.2)

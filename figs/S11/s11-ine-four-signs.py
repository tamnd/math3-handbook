"""S11, Chapter 10, fig:ine-four-signs. The solution sets of x < 2, x > 2, x <= 2 and x >= 2 on four number lines,
drawn by ray() from the same end 2: an open dot leaves 2 out, a closed dot takes 2 in. The sign fixes the side and
the dot."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U, X0 = -3, 7, 0.5, 2.2
ROWS = [("x < 2", False, False), ("x > 2", False, True), ("x \\le 2", True, False), ("x \\ge 2", True, True)]


ALT = ("Four number lines from minus 3 to 7, each with a thick ray that starts at 2. For x less than 2: an open "
       "dot, ray to the left. For x greater than 2: an open dot, ray to the right. For x at most 2: a closed dot, "
       "ray to the left. For x at least 2: a closed dot, ray to the right.")


@figure("s11-ine-four-signs", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    for i, (tex, closed, right) in enumerate(ROWS):
        y = -i * 1.15
        out += text(0, y, f"${tex}$", anchor="west")
        out += numberline(LO, HI, y, U, x0=X0)
        out += ray(LO, HI, 2, closed, right, y, U, X0)
    return out

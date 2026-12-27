"""S11, Chapter 10, fig:ine-double. The double inequality -2 < x <= 3 is two inequalities at once. The first two lines
show the rays of x > -2 and x <= 3; the third shows where both hold: the segment with an open dot at -2 and a
closed dot at 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U, X0 = -5, 6, 0.6, 2.8


ALT = ("Three number lines from minus 5 to 6. For x greater than minus 2: an open dot at minus 2 and a thick ray "
       "to the right. For x at most 3: a closed dot at 3 and a thick ray to the left. For both together: a thick "
       "segment from an open dot at minus 2 to a closed dot at 3.")


@figure("s11-ine-double", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    rows = [("x > -2", lambda y: ray(LO, HI, -2, False, True, y, U, X0)),
            ("x \\le 3", lambda y: ray(LO, HI, 3, True, False, y, U, X0)),
            ("-2 < x \\le 3", lambda y: segment(LO, HI, -2, 3, False, True, y, U, X0))]
    for i, (tex, draw) in enumerate(rows):
        y = -i * 1.2
        out += text(0, y, f"${tex}$", anchor="west")
        out += numberline(LO, HI, y, U, x0=X0) + draw(y)
    return out

"""S11, Chapter 10, fig:ine-read-lines, for exr:ine-read-lines. Three solution sets to read as inequalities: (a) the
ray x > 1, (b) the ray x <= -2, (c) the segment -1 < x <= 4."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U, X0 = -4, 6, 0.55, 0.9


ALT = ("Three number lines from minus 4 to 6. (a): an open dot at 1 and a thick ray to the right. (b): a closed "
       "dot at minus 2 and a thick ray to the left. (c): a thick segment from an open dot at minus 1 to a closed "
       "dot at 4.")


@figure("s11-ine-read-lines", alt=ALT)
def tikz(_canvas) -> str:
    rows = [("(a)", lambda y: ray(LO, HI, 1, False, True, y, U, X0)),
            ("(b)", lambda y: ray(LO, HI, -2, True, False, y, U, X0)),
            ("(c)", lambda y: segment(LO, HI, -1, 4, False, True, y, U, X0))]
    out = ""
    for i, (lab, draw) in enumerate(rows):
        y = -i * 1.15
        out += text(0, y, lab, anchor="west")
        out += numberline(LO, HI, y, U, x0=X0) + draw(y)
    return out

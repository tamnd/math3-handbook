"""Chapter 2 exercises: ten frames to read: (a) 3, (b) 9, (c) 5, (d) 0, (e) 8."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    o = ""
    for k, (lab, n) in enumerate((("(a)", 3), ("(b)", 9), ("(c)", 5), ("(d)", 0), ("(e)", 8))):
        r, c = divmod(k, 3)
        x, y = c * 3.2, -r * 1.6
        o += text(x - 0.1, y + 0.55, lab, anchor="east") + ten_frame(x, y, n, 0, cell=0.5)
    return o

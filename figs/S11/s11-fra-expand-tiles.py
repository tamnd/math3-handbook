"""S11, Chapter 8, fig:fra-expand-tiles. Algebra tiles for 3(x - 2) = 3x - 6 and 2(x + 1) = 2x + 2. Each row is one copy of the bracket."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402


def group(x0, copies, inner, left, right):
    out, y = "", 0.0
    width = 0.0
    for c in range(copies):
        code, w, h = tiles(x0, y, inner, per_row=1, vertical=False)
        out += code
        out += loop(x0 - 0.08, y - 0.08, x0 + w + 0.08, y + h + 0.08)
        width = w
        y += h + 0.3
    top = y - 0.3
    out += text(x0 + width / 2, top + 0.45, f"${left}$")
    out += text(x0 + width / 2, -0.55, f"${right}$")
    return out


ALT = ("Left: three looped rows, each with one long tile x and two dashed tiles minus 1; above them stands 3 times "
       "the bracket x minus 2, and below them 3x minus 6. Right: two looped rows, each with one long tile x and "
       "one unit tile; above them stands 2 times the bracket x plus 1, and below them 2x plus 2.")


@figure("s11-fra-expand-tiles", alt=ALT)
def tikz(_canvas) -> str:
    out = group(0.0, 3, ["x", "-1", "-1"], "3(x - 2)", "3x - 6")
    out += group(4.2, 2, ["x", "1"], "2(x + 1)", "2x + 2")
    return out

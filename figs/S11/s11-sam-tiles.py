"""S11, Chapter 4, fig:sam-tiles. (a) Two rows of x + 3 in algebra tiles. (b) The same tiles sorted: 2 x tiles and
6 unit tiles. The tiles are counted here (2 * 1 = 2 x tiles, 2 * 3 = 6 units), whatever the length x is."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402


ALT = ("Left, (a), 2 times the bracket x plus 3: two looped rows, each with one long tile x and 3 unit tiles. "
       "Right, (b), 2x plus 6: the 2 long tiles x under each other, and beside them the 6 unit tiles in two rows.")


@figure("s11-sam-tiles", alt=ALT)
def tikz(_canvas) -> str:
    a = ""
    y = 0.0
    xs_a = units_a = 0
    for r in range(2):
        kinds = ["x", "1", "1", "1"]
        c, w, h = tiles(0, y, kinds, vertical=False, per_row=1)
        a += c
        xs_a += kinds.count("x")
        units_a += kinds.count("1")
        a += loop(-0.1, y - 0.1, w + 0.1, y + h + 0.1)
        y += h + 0.35
    wa = w
    c1, w1, h1 = tiles(0, 0.0, ["x"], vertical=False)
    c2, _, _ = tiles(0, h1 + 0.35, ["x"], vertical=False)
    c3, w3, h3 = tiles(w1 + 0.4, 0.0, ["1"] * 6, per_row=2)
    assert (xs_a, units_a) == (2, 6)
    b = c1 + c2 + c3
    wb = w1 + 0.4 + w3
    return panels([(a, wa, "$2(x + 3)$"), (b, wb, "$2x + 6$")], gap=1.6, ycap=-0.3)

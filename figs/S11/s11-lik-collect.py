"""S11, Chapter 3, fig:lik-collect. (a) the tiles of 2x + 3 and 3x + 1; (b) the same tiles sorted by shape and
looped: 5 x tiles and 4 unit tiles. The counts of (b) are the sums of the counts of (a)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

PARTS = [(2, 3), (3, 1)]   # 2x + 3 and 3x + 1


ALT = ("Left, (a): 2 long tiles x and 3 unit tiles, a plus sign, then 3 long tiles x and 1 unit tile, for 2x plus "
       "3 plus 3x plus 1. Right, (b): a loop around 5 long tiles x and a loop around 4 unit tiles, for 5x plus 4.")


@figure("s11-lik-collect", alt=ALT)
def tikz(_canvas) -> str:
    a = sum(p[0] for p in PARTS)
    b = sum(p[1] for p in PARTS)
    assert (a, b) == (5, 4)
    first, x = "", 0.0
    for i, (pa, pb) in enumerate(PARTS):
        c, w, h = tiles(x, 0, ["x"] * pa + ["1"] * pb)
        first += c
        x += w + 0.55
        if i < len(PARTS) - 1:
            first += text(x - 0.275, TX / 2, "$+$")
    w1 = x - 0.55
    second, wx, hx = tiles(0, 0, ["x"] * a)
    second += loop(-0.08, -0.08, wx + 0.08, hx + 0.08)
    cu, wu, hu = tiles(wx + 0.35, 0, ["1"] * b)
    second += cu + loop(wx + 0.27, -0.08, wx + 0.35 + wu + 0.08, hu + 0.08)
    w2 = wx + 0.35 + wu
    return panels([(first, w1, f"${lin(*PARTS[0])} + {lin(*PARTS[1])}$"), (second, w2, f"${lin(a, b)}$")],
                  gap=1.3, ycap=-0.2)

"""S11, Chapter 10, fig:ine-balance. Two panels: the balance of 2x + 3 against 11 for x = 3 and for x = 5. The tilt
comes from balance_eq, which compares the two sides for the given x: for x = 3 the left pan holds 9 and rises
(9 < 11); for x = 5 it holds 13 and sinks (13 > 11). The program asserts both comparisons."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

HALF, PAN = 1.7, 2.3


ALT = ("Two balances, each with 2 boxes x and 3 squares on the left pan and 11 squares on the right pan. Left, "
       "(a), for x equal to 3: the right pan hangs lower, 9 is less than 11. Right, (b), for x equal to 5: the "
       "left pan hangs lower, 13 is greater than 11.")


@figure("s11-ine-balance", alt=ALT)
def tikz(_canvas) -> str:
    items = []
    for v in (3, 5):
        left = 2 * v + 3
        sign = "<" if left < 11 else ">"
        assert (left < 11) == (v == 3)
        code = balance_eq(2, 3, 0, 11, value=v, ox=HALF + PAN / 2, half=HALF, pan=PAN)
        items.append((code, 2 * HALF + PAN, f"$x = {v}$: ${left} {sign} 11$"))
    return panels(items, gap=0.9, ycap=-0.6)

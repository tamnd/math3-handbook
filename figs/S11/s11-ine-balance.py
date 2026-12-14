"""S11, Chapter 10, fig:ine-balance. Two panels: the balance of 2x + 3 against 11 for x = 3 and for x = 5. The tilt
comes from balance_eq, which compares the two sides for the given x: for x = 3 the left pan holds 9 and rises
(9 < 11); for x = 5 it holds 13 and sinks (13 > 11). The program asserts both comparisons."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

HALF, PAN = 1.7, 2.3


def tikz() -> str:
    items = []
    for v in (3, 5):
        left = 2 * v + 3
        sign = "<" if left < 11 else ">"
        assert (left < 11) == (v == 3)
        code = balance_eq(2, 3, 0, 11, value=v, ox=HALF + PAN / 2, half=HALF, pan=PAN)
        items.append((code, 2 * HALF + PAN, f"$x = {v}$: ${left} {sign} 11$"))
    return panels(items, gap=0.9, ycap=-0.6)

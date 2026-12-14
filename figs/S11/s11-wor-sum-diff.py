"""S11, Chapter 9, fig:wor-sum-diff. Two numbers add up to 50 and differ by 14. The program computes the small number
(50 - 14) / 2 = 18 and asserts 18 + 32 = 50. Bars to scale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_wor import *

SUM, DIFF = 50, 14
SMALL = (SUM - DIFF) // 2
S = 0.2


def tikz() -> str:
    assert SMALL + (SMALL + DIFF) == SUM
    c1, _ = bar(0, 0, [(SMALL, "s", "x")], scale=S)
    c2, end = bar(0, -0.9, [(SMALL, "s", "x"), (DIFF, "14", "n")], scale=S)
    out = c1 + rowlabel(0, 0, "small") + c2 + rowlabel(0, -0.9, "large")
    out += vspan(end + 0.4, -0.9, 0.6, f"{SUM}")
    out += span(SMALL * S, end, 0.25, f"{DIFF}", above=True)
    out += text(end / 2, -1.45, f"$2s + {DIFF} = {SUM}$", size="\\small")
    return out

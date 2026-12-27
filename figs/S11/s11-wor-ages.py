"""S11, Chapter 9, fig:wor-ages. Mia is 3 times as old as Leo, and their ages add up to 32. Four equal bars make 32; the program
computes one bar, 8, and asserts that 8 + 3 * 8 = 32. Bars to scale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_wor import *

from mhb.figlib import figure  # noqa: E402

TIMES, SUM = 3, 32
L = SUM // (TIMES + 1)
S = 0.22


ALT = ("A bar model. The bar of Leo is one part l, and the bar of Mia is three such parts. The two bars together "
       "are marked 32 years, and below stands 4l equals 32.")


@figure("s11-wor-ages", alt=ALT)
def tikz(_canvas) -> str:
    assert L + TIMES * L == SUM
    c1, _ = bar(0, 0, [(L, "\\ell", "x")], scale=S)
    c2, end = bar(0, -0.9, [(L, "\\ell", "x")] * TIMES, scale=S)
    out = c1 + rowlabel(0, 0, "Leo") + c2 + rowlabel(0, -0.9, "Mia")
    out += vspan(end + 0.4, -0.9, 0.6, f"{SUM} \\text{{ years}}")
    out += text(end / 2, -1.45, f"$4\\ell = {SUM}$", size="\\small")
    return out

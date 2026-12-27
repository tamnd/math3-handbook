"""S11, Chapter 6, fig:und-bar-times. The equation 4x = 28 as a bar model. (a) A bar of 28 made of 4 equal parts
x. (b) Cut the bar into 4 equal parts: one part is 28 / 4 = 7. The part is computed and asserted to give 28 four
times over."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

K, TOTAL, SC = 4, 28, 0.3


ALT = ("Two bars of length 28. (a), 4x equals 28: the bar is made of 4 equal parts x. (b), x equals 28 divided by "
       "4 equals 7: the bar is cut into 4 equal parts; the first is grey and marked 7, and the other three are "
       "dashed and empty.")


@figure("s11-und-bar-times", alt=ALT)
def tikz(_canvas) -> str:
    x = TOTAL // K
    assert K * x == TOTAL
    out, end = bar(0, 0, [(x, "x", "x")] * K, scale=SC)
    out += span(0, end, 0.85, f"{TOTAL}")
    out += text(end / 2, -0.2, f"(a) ${K}x = {TOTAL}$", anchor="north")
    out2, _ = bar(0, -2.2, [(x, f"{x}", "n")] + [(x, "", "e")] * (K - 1), scale=SC)
    out += out2 + span(0, end, -1.35, f"{TOTAL}")
    out += text(end / 2, -2.4, f"(b) $x = {TOTAL} \\div {K} = {x}$", anchor="north")
    return out

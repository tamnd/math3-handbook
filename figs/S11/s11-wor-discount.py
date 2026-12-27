"""S11, Chapter 9, fig:wor-discount. After 20 percent off, a jacket costs 48 euros. The full price is 5 equal parts of 20
percent; the program computes one part, 48 / 4 = 12, and asserts that 4 parts are 48. Bar to scale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

PAY, OFF = 48, 20
PARTS = 100 // OFF
PART = PAY // (PARTS - 1)
S = 0.12


ALT = ("A bar p equals 100 percent, made of 5 equal parts. The first 4 parts are grey, each marked 12, and "
       "together they are marked 48 equals 80 percent. The last part is dashed and marked 20 percent off.")


@figure("s11-wor-discount", alt=ALT)
def tikz(_canvas) -> str:
    assert PART * (PARTS - 1) == PAY
    segs = [(PART, f"{PART}", "n")] * (PARTS - 1) + [(PART, "", "e")]
    c, end = bar(0, 0, segs, scale=S)
    out = c
    out += span(0, PART * (PARTS - 1) * S, -0.3, f"{PAY} = 80\\%", above=False)
    out += span(0, end, 0.9, f"p = 100\\%", above=True)
    out += text(end - PART * S / 2, 0.3, "$20\\%$ off", size="\\small")
    return out

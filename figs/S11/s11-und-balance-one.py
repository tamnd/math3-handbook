"""S11, Chapter 6, fig:und-balance-one. The balance of 3x + 5 = 20, one step. (a) The level scale of 3x + 5 = 20,
with 5 units crossed on each pan: they are taken away. (b) What is left, 3x and 15, is still level. The numbers
are asserted: 20 - 5 = 15 and 15 is a multiple of 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, R = 3, 5, 20
HALF, PAN = 1.7, 2.3
WID = 2 * HALF + PAN


ALT = ("Left, (a), 3x plus 5 equals 20: a level balance with 3 boxes x and 5 squares on the left pan and 20 "
       "squares on the right pan; 5 squares are crossed out on each pan. Right, (b), 3x equals 15: a level balance "
       "with 3 boxes x against 15 squares.")


@figure("s11-und-balance-one", alt=ALT)
def tikz(_canvas) -> str:
    assert R - B == 15 and (R - B) % A == 0
    a = balance_eq(A, B, 0, R, show=False, cross_left=(0, B), cross_right=(0, B), ox=WID / 2, half=HALF, pan=PAN)
    b = balance_eq(A, 0, 0, R - B, show=False, ox=WID / 2, half=HALF, pan=PAN)
    return panels([(a, WID, f"${lin(A, B)} = {R}$"), (b, WID, f"${lin(A, 0)} = {R - B}$")], gap=0.8, ycap=-0.2)

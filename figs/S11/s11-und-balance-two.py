"""S11, Chapter 6, fig:und-balance-two. The balance of 3x = 15, the second step. (a) The level scale of 3x = 15.
(b) Keep one third of each pan: x on the left, 5 on the right, still level. The share 15 / 3 = 5 is computed and
asserted."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, R = 3, 15
HALF, PAN = 1.7, 2.3
WID = 2 * HALF + PAN


ALT = ("Left, (a), 3x equals 15: a level balance with 3 boxes x on the left pan and 15 squares on the right pan. "
       "Right, (b), x equals 5: a level balance with 1 box x on the left pan and 5 squares on the right pan.")


@figure("s11-und-balance-two", alt=ALT)
def tikz(_canvas) -> str:
    x = R // A
    assert A * x == R
    a = balance_eq(A, 0, 0, R, show=False, ox=WID / 2, half=HALF, pan=PAN)
    b = balance_eq(1, 0, 0, x, show=False, ox=WID / 2, half=HALF, pan=PAN)
    return panels([(a, WID, f"${lin(A, 0)} = {R}$"), (b, WID, f"$x = {x}$")], gap=0.8, ycap=-0.2)

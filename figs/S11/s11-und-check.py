"""S11, Chapter 6, fig:und-check. Check an answer of 2x + 7 = 19 on a balance: put the answer in each box.
(a) x = 6: both pans hold 19 and the scale is level. (b) x = 13: the left pan holds 2 * 13 + 7 = 33, so it tips
down. The two sides are computed here, and the tilt comes from their difference."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, R = 2, 7, 19
HALF, PAN = 1.6, 2.4
WID = 2 * HALF + PAN


def scale(v):
    left = A * v + B
    tilt = max(-8.0, min(8.0, 2.0 * (left - R)))
    code = balance(items(A, B), items(0, R), tilt, f"{v}", f"{A} \\cdot {v} + {B} = {left}", f"{R}", HALF, PAN, WID / 2)
    return code, WID, f"$x = {v}$"


ALT = ("Two balances, each with 2 boxes and 7 squares on the left pan and 19 squares on the right pan. Left, (a), "
       "x equals 6: 2 times 6 plus 7 equals 19, and the balance is level. Right, (b), x equals 13: 2 times 13 plus "
       "7 equals 33, and the left pan hangs lower.")


@figure("s11-und-check", alt=ALT)
def tikz(_canvas) -> str:
    assert A * 6 + B == R and A * 13 + B == 33
    return panels([scale(6), scale(13)], gap=1.0, ycap=-0.65)

"""S11, Chapter 6, fig:und-check. Check an answer of 2x + 7 = 19 on a balance: put the answer in each box.
(a) x = 6: both pans hold 19 and the scale is level. (b) x = 13: the left pan holds 2 * 13 + 7 = 33, so it tips
down. The two sides are computed here, and the tilt comes from their difference."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

A, B, R = 2, 7, 19
HALF, PAN = 1.6, 2.4
WID = 2 * HALF + PAN


def scale(v):
    left = A * v + B
    tilt = max(-8.0, min(8.0, 2.0 * (left - R)))
    code = balance(items(A, B), items(0, R), tilt, f"{v}", f"{A} \\cdot {v} + {B} = {left}", f"{R}", HALF, PAN, WID / 2)
    return code, WID, f"$x = {v}$"


def tikz() -> str:
    assert A * 6 + B == R and A * 13 + B == 33
    return panels([scale(6), scale(13)], gap=1.0, ycap=-0.65)

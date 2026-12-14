"""S11, Chapter 6, fig:und-one-side. A step done to one pan only. (a) The level scale of 3x + 5 = 20, which holds
for x = 5. (b) Take 5 from the left pan only: with x = 5 the left pan holds 15 and the right pan 20, so the scale
tips toward the right. The tilt comes from the difference 15 - 20, computed here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

A, B, R = 3, 5, 20
HALF, PAN = 1.7, 2.3
WID = 2 * HALF + PAN


def tikz() -> str:
    x = (R - B) // A
    diff = A * x - R
    assert A * x + B == R and diff == -5
    tilt = max(-8.0, min(8.0, 2.0 * diff))
    a = balance(items(A, B), items(0, R), 0.0, "x", f"{lin(A, B)}", f"{R}", HALF, PAN, WID / 2)
    b = balance(items(A, B, 0, B), items(0, R), tilt, "x", f"{A * x}", f"{R}", HALF, PAN, WID / 2)
    return panels([(a, WID, f"${lin(A, B)} = {R}$"), (b, WID, "left pan only")], gap=0.8, ycap=-0.65)

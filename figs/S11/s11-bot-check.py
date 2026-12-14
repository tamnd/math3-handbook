"""S11, Chapter 7, fig:bot-check. The value of each box put in as units. (a) x = 2: the pans of 3x + 4 = x + 10 hold
3*2 + 4 = 10 and 2 + 10 = 12 units, and the beam tilts to the heavier right pan; (b) x = 3: 13 and 13, level. The
counts and the direction of the tilt are computed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

A, B, C, D = 3, 4, 1, 10


def one(v: int) -> str:
    left, right = A * v + B, C * v + D
    diff = left - right
    tilt = max(-8.0, min(8.0, 2.0 * diff))
    return balance(["1"] * left, ["1"] * right, tilt, "x", f"3 \\cdot {v} + 4 = {left}", f"{v} + 10 = {right}",
                   half=HALF, pan=PAN, ox=BW / 2)


def tikz() -> str:
    assert (A * 2 + B, C * 2 + D) == (10, 12) and A * 3 + B == C * 3 + D == 13
    return panels([(one(2), BW, "$x = 2$: tilts"), (one(3), BW, "$x = 3$: level")], gap=PGAP, ycap=YCAP)

"""S11, Chapter 5, fig:bal-level. The balance of 2x + 3 = 9 when each box holds 3. The program checks that both pans
weigh 9, so the scale is drawn level."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

A, B, C, D, X = 2, 3, 0, 9, 3


def tikz() -> str:
    assert A * X + B == C * X + D == 9
    out = balance_eq(A, B, C, D, "x", value=X)
    out += text(0, -0.75, f"$x = {X}$: ${A * X + B} = {C * X + D}$", anchor="north")
    return out

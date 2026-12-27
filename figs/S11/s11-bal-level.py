"""S11, Chapter 5, fig:bal-level. The balance of 2x + 3 = 9 when each box holds 3. The program checks that both pans
weigh 9, so the scale is drawn level."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, C, D, X = 2, 3, 0, 9, 3


ALT = ("A level balance. The left pan holds 2 boxes x and 3 small squares and is labelled 2x plus 3. The right pan "
       "holds 9 small squares and is labelled 9. Under the balance stands: x equals 3, 9 equals 9.")


@figure("s11-bal-level", alt=ALT)
def tikz(_canvas) -> str:
    assert A * X + B == C * X + D == 9
    out = balance_eq(A, B, C, D, "x", value=X)
    out += text(0, -0.75, f"$x = {X}$: ${A * X + B} = {C * X + D}$", anchor="north")
    return out

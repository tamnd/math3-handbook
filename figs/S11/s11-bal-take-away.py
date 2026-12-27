"""S11, Chapter 5, fig:bal-take-away. (a) The balance of 2x + 3 = 9 with 3 units crossed out on each pan; (b) the
balance that is left, 2x = 6. The program checks that both scales are level for x = 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bal import *

from mhb.figlib import figure  # noqa: E402

A, B, C, D, T, X = 2, 3, 0, 9, 3, 3


ALT = ("Left, (a): a level balance with 2 boxes x and 3 squares on the left pan and 9 squares on the right pan; 3 "
       "squares are crossed out on each pan. Right, (b): a level balance with 2 boxes x on the left pan and 6 "
       "squares on the right pan.")


@figure("s11-bal-take-away", alt=ALT)
def tikz(_canvas) -> str:
    assert A * X + B == C * X + D and A * X + B - T == C * X + D - T
    a, w = scale_panel(A, B, C, D, cross_left=(0, T), cross_right=(0, T))
    b, _ = scale_panel(A, B - T, C, D - T)
    return panels([(a, w, eq(A, B, C, D) + f", take away ${T}$"), (b, w, eq(A, B - T, C, D - T))], gap=1.0, ycap=-0.2)

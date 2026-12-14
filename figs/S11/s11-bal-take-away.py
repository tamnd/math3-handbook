"""S11, Chapter 5, fig:bal-take-away. (a) The balance of 2x + 3 = 9 with 3 units crossed out on each pan; (b) the
balance that is left, 2x = 6. The program checks that both scales are level for x = 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bal import *

A, B, C, D, T, X = 2, 3, 0, 9, 3, 3


def tikz() -> str:
    assert A * X + B == C * X + D and A * X + B - T == C * X + D - T
    a, w = scale_panel(A, B, C, D, cross_left=(0, T), cross_right=(0, T))
    b, _ = scale_panel(A, B - T, C, D - T)
    return panels([(a, w, eq(A, B, C, D) + f", take away ${T}$"), (b, w, eq(A, B - T, C, D - T))], gap=1.0, ycap=-0.2)

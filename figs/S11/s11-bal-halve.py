"""S11, Chapter 5, fig:bal-halve. (a) The balance of 2x = 6; (b) each pan halved, x = 3. The program checks that the
halves are whole and that both scales are level for x = 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bal import *

A, D, K, X = 2, 6, 2, 3


def tikz() -> str:
    assert D % K == 0 and A % K == 0 and A * X == D and (A // K) * X == D // K
    a, w = scale_panel(A, 0, 0, D)
    b, _ = scale_panel(A // K, 0, 0, D // K)
    return panels([(a, w, eq(A, 0, 0, D) + ", halve"), (b, w, eq(A // K, 0, 0, D // K))], gap=1.0, ycap=-0.2)

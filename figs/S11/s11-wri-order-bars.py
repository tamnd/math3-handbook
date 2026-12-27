"""S11, Chapter 2, fig:wri-order-bars. The bars of 2(n + 3) and 2n + 3 for n = 5, drawn to scale. The program computes
the values 16 and 13 that the labels print."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N, A = 5, 3
SC = 0.35


ALT = ("Two bars. The bar of 2 times the bracket n plus 3 is made of n, 3, n and 3 and is marked 16 for n equal to "
       "5. The bar of 2n plus 3 is made of n, n and 3, is shorter, and is marked 13 for n equal to 5.")


@figure("s11-wri-order-bars", alt=ALT)
def tikz(_canvas) -> str:
    assert 2 * (N + A) == 16 and 2 * N + A == 13
    out = text(-0.2, 1.25, "$2(n + 3)$", anchor="east") + text(-0.2, 0.3, "$2n + 3$", anchor="east")
    c, e1 = bar(0, 0.95, [(N, "n", "x"), (A, "3", "n"), (N, "n", "x"), (A, "3", "n")], scale=SC)
    out += c + text(e1 + 0.2, 1.25, f"${2 * (N + A)}$ for $n = {N}$", anchor="west")
    c, e2 = bar(0, 0, [(N, "n", "x"), (N, "n", "x"), (A, "3", "n")], scale=SC)
    out += c + text(e2 + 0.2, 0.3, f"${2 * N + A}$ for $n = {N}$", anchor="west")
    return out

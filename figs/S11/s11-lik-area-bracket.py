"""S11, Chapter 3, fig:lik-area-bracket. The area model of 3(x + 2): height 3 units, width x + 2, cut into parts of
areas 3x and 6. The length drawn for x (XL) is not a whole number of units, because x is any number."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

K, B = 3, 2
U = 0.5          # cm for a unit
XL = 2.3         # the length drawn for x


def tikz() -> str:
    assert abs(XL / U - round(XL / U)) > 0.1
    out = area(0, 0, [(XL, "x"), (B * U, f"{B}")], [(K * U, f"{K}")], [[f"{K}x", f"{K * B}"]],
               [["accent!20", "muted!25"]])
    out += span(0, XL + B * U, -0.35, f"x + {B}", above=False)
    return out

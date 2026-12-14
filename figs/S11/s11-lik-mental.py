"""S11, Chapter 3, fig:lik-mental. 6 times 47 by area: the rectangle 6 by 47 (drawn to scale, S cm for each unit)
is cut into 6 by 40 and 6 by 7, of areas 240 and 42; 240 + 42 = 282 = 6 * 47 (asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

A, B, C = 6, 40, 7
S = 0.09     # cm for each unit of length


def tikz() -> str:
    assert A * (B + C) == A * B + A * C == 282
    out = area(0, 0, [(B * S, f"{B}"), (C * S, f"{C}")], [(A * S, f"{A}")], [[f"{A * B}", f"{A * C}"]],
               [["accent!20", "muted!25"]])
    out += span(0, (B + C) * S, -0.35, f"{B + C}", above=False)
    return out

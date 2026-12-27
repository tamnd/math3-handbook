"""S11, Chapter 3, fig:lik-mental. 6 times 47 by area: the rectangle 6 by 47 (drawn to scale, S cm for each unit)
is cut into 6 by 40 and 6 by 7, of areas 240 and 42; 240 + 42 = 282 = 6 * 47 (asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, C = 6, 40, 7
S = 0.09     # cm for each unit of length


ALT = ("A long rectangle of height 6 and width 47, cut into two parts. The left part has width 40 and area 240, "
       "and the right part has width 7 and area 42.")


@figure("s11-lik-mental", alt=ALT)
def tikz(_canvas) -> str:
    assert A * (B + C) == A * B + A * C == 282
    out = area(0, 0, [(B * S, f"{B}"), (C * S, f"{C}")], [(A * S, f"{A}")], [[f"{A * B}", f"{A * C}"]],
               [["accent!20", "muted!25"]])
    out += span(0, (B + C) * S, -0.35, f"{B + C}", above=False)
    return out

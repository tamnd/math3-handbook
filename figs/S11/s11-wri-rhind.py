"""S11, Chapter 2, fig:wri-rhind. Problem 24 of the Rhind papyrus, "a quantity and its quarter make 15", as a bar
model. The quantity is 4 equal parts and its quarter 1 more part; the program computes the part 15 / 5 = 3 and
asserts 4 * 3 + 3 = 15."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

TOTAL, PARTS = 15, 5
SC = 0.32


ALT = ("A bar of 5 equal parts. The first 4 parts are tinted and together marked x. The fifth part is grey and "
       "marked x over 4. The whole bar is marked 15.")


@figure("s11-wri-rhind", alt=ALT)
def tikz(_canvas) -> str:
    part = TOTAL // PARTS
    assert part * PARTS == TOTAL and 4 * part + part == TOTAL
    segs = [(part, "", "x")] * 4 + [(part, "\\tfrac{x}{4}", "n")]
    c, e = bar(0, 0, segs, h=0.7, scale=SC)
    out = c
    out += span(0, 4 * part * SC, 1.0, "x")
    out += span(0, e, -0.35, f"{TOTAL}", above=False)
    return out

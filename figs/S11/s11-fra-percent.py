"""S11, Chapter 8, fig:fra-percent. A coat costs 20 percent less in a sale, and the sale price is 64 euros. The bar of the old price x
has 5 parts of 20 percent; 4 parts are 64, so one part is 16 and x = 80."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

SALE, OFF = 64, 20
W = 1.3


ALT = ("A bar x made of 5 equal parts of 20 percent. The first 4 parts are tinted, and the measure under them says "
       "80 percent of x equals 64. The last part is dashed and marked off.")


@figure("s11-fra-percent", alt=ALT)
def tikz(_canvas) -> str:
    parts = 100 // OFF
    one = Fraction(SALE, parts - 1)
    x = one * parts
    assert x - Fraction(OFF, 100) * x == SALE and x == 80
    out = ""
    for k in range(parts):
        last = k == parts - 1
        style = "draw=ink, dashed, fill=white" if last else "draw=ink, fill=accent!22"
        out += f"\\filldraw[{style}, line width={CONSTR}pt] ({k * W:.2f},0) rectangle ({(k + 1) * W:.2f},0.7);\n"
        out += text((k + 0.5) * W, 0.35, f"${OFF}\\%$")
    out += span(0, parts * W, 1.05, "x")
    out += span(0, (parts - 1) * W, -0.35, f"{100 - OFF}\\% \\text{{ of }} x = {SALE}", above=False)
    out += text((parts - 0.5) * W, -0.12, "off", anchor="north")
    return out

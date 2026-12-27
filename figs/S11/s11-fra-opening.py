"""S11, Chapter 8, fig:fra-opening. Three friends share a bill of x euros. Ana pays half, Ben pays a third, and Chris pays
the last 10 euros. The bar of the bill is cut into sixths: Ana has 3, Ben 2 and Chris 1, so a sixth is 10 euros."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

X = 60                     # the bill
W = 1.5                    # the width of one sixth, in cm
PARTS = [("Ana", 3, "accent!22", "\\tfrac{x}{2}"), ("Ben", 2, "muted!25", "\\tfrac{x}{3}"), ("Chris", 1, "white", "10")]


ALT = ("A bar x cut into 6 equal parts. The first 3 parts are tinted and marked x over 2, Ana. The next 2 parts "
       "are grey and marked x over 3, Ben. The last part is white and marked 10, Chris.")


@figure("s11-fra-opening", alt=ALT)
def tikz(_canvas) -> str:
    assert Fraction(X, 2) + Fraction(X, 3) + 10 == X
    out, x, h = "", 0.0, 0.7
    for name, k, fill, lab in PARTS:
        for j in range(k):
            out += f"\\filldraw[draw=ink, fill={fill}, line width={CONSTR}pt] ({x + j * W:.2f},0) rectangle ({x + (j + 1) * W:.2f},{h:.2f});\n"
        out += f"\\draw[ink, line width={VECTOR}pt] ({x:.2f},0) rectangle ({x + k * W:.2f},{h:.2f});\n"
        out += span(x, x + k * W, -0.35, lab, above=False)
        out += text(x + k * W / 2, -1.05, name)
        x += k * W
    assert x == 6 * W
    out += span(0, x, h + 0.35, "x")
    out += text(5.5 * W, h / 2, "$10$")
    return out

"""S11, Chapter 8, fig:fra-numerator. Half of x + 1 is not x/2 + 1. The bars are drawn for x = 6: half of the bar
x + 1 is 7/2, but x/2 + 1 is 4. The program computes both lengths and checks that they differ."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

X = 6
S = 0.9


ALT = ("Two bars with the same left end. The upper bar is x plus 1; a thick mark in its middle shows its half, x "
       "plus 1 over 2, equal to 7 halves. The lower bar is x over 2 plus 1, equal to 4, and it ends to the right "
       "of that mark.")


@figure("s11-fra-numerator", alt=ALT)
def tikz(_canvas) -> str:
    half = Fraction(X + 1, 2)
    wrong = Fraction(X, 2) + 1
    assert half == Fraction(7, 2) and wrong == 4 and half != wrong
    out = ""
    code, e = bar(0, 1.9, [(X, "x", "x"), (1, "1", "n")], scale=S)
    out += code + text(-0.3, 2.2, "$x + 1$", anchor="east")
    hx = float(half) * S
    out += f"\\draw[accent, line width={CURVE}pt] ({hx:.2f},1.75) -- ({hx:.2f},2.65);\n"
    out += span(0, hx, 2.95, f"\\tfrac{{x + 1}}{{2}} = {num(half)}")
    code, e2 = bar(0, 0.4, [(Fraction(X, 2), "\\tfrac{x}{2}", "x"), (1, "1", "n")], scale=S)
    out += code + text(-0.3, 0.7, "$\\tfrac{x}{2} + 1$", anchor="east")
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] ({hx:.2f},1.75) -- ({hx:.2f},1.1);\n"
    out += span(0, float(wrong) * S, -0.05, f"\\tfrac{{x}}{{2}} + 1 = {num(wrong)}", above=False)
    return out

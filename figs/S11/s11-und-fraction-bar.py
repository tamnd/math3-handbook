"""S11, Chapter 6, fig:und-fraction-bar. The equation 4x + 1 = 7 has a fraction as its answer. (a) Four parts x
and a part 1 make 7; without the 1 the four parts make 6. (b) Cut 6 units into 4 equal parts: each part is 3/2.
The part is computed as an exact fraction and asserted: 4 * 3/2 + 1 = 7."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

A, B, R, SC = 4, 1, 7, 0.9


ALT = ("(a), 4x plus 1 equals 7: a bar of length 7 made of four parts x, together 6, and a grey part 1. (b), x "
       "equals 6 divided by 4 equals 3 halves: a grey bar of 6 units with three thick marks that cut it into 4 "
       "equal parts; the first part is marked x equals 3 halves.")


@figure("s11-und-fraction-bar", alt=ALT)
def tikz(_canvas) -> str:
    x = Fraction(R - B, A)
    assert A * x + B == R and x == Fraction(3, 2)
    out, end = bar(0, 0, [(x, "x", "x")] * A + [(B, f"{B}", "n")], scale=SC)
    out += span(0, end, 0.85, f"{R}")
    out += span(0, float(A * x) * SC, -0.3, f"{R - B}", above=False)
    out += text(end / 2, -1.0, f"(a) ${lin(A, B)} = {R}$", anchor="north")
    y = -2.9
    code, _ = bar(0, y, [(1, "", "n")] * (R - B), scale=SC)
    out += code
    for k in range(1, A):
        xx = float(k * x) * SC
        out += f"\\draw[accent, line width={CURVE}pt] ({xx:.3f},{y - 0.15:.3f}) -- ({xx:.3f},{y + 0.75:.3f});\n"
    out += span(0, float(x) * SC, y + 0.95, f"x = \\tfrac{{{x.numerator}}}{{{x.denominator}}}")
    out += text(end / 2, y - 0.3, f"(b) $x = {R - B} \\div {A} = \\tfrac{{{x.numerator}}}{{{x.denominator}}}$", anchor="north")
    return out

"""S11, Chapter 8, fig:fra-bar-thirds. A bar model for x/3 + x/4 = 7. Cut the bar x into 12 equal parts: a third is 4 parts and a quarter
is 3 parts, so 7 parts make 7, one part is 1, and x = 12."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

N = 12          # the common denominator
W = 0.6
TOTAL = 7


def cells(x, y, k, fill):
    return "".join(f"\\filldraw[draw=ink, fill={fill}, line width={CONSTR}pt] ({x + j * W:.2f},{y:.2f}) rectangle ({x + (j + 1) * W:.2f},{y + 0.6:.2f});\n" for j in range(k))


ALT = ("A white bar x cut into 12 equal parts, with thicker lines after the fourth and the eighth part. Under it a "
       "shorter bar of the same parts for x over 3 plus x over 4: 4 tinted parts marked x over 3 and 3 grey parts "
       "marked x over 4. The whole shorter bar is marked 7.")


@figure("s11-fra-bar-thirds", alt=ALT)
def tikz(_canvas) -> str:
    third, quarter = N // 3, N // 4
    part = Fraction(TOTAL, third + quarter)
    x = part * N
    assert x / 3 + x / 4 == TOTAL and x == 12
    out = cells(0, 1.6, N, "white")
    out += f"\\draw[ink, line width={VECTOR}pt] (0,1.6) rectangle ({N * W:.2f},2.2);\n"
    for k in (third, 2 * third):
        out += f"\\draw[ink, line width={VECTOR}pt] ({k * W:.2f},1.6) -- ({k * W:.2f},2.2);\n"
    out += span(0, N * W, 2.55, "x")
    out += text(-0.3, 1.9, "$x$", anchor="east")
    out += cells(0, 0, third, "accent!22") + cells(third * W, 0, quarter, "muted!25")
    out += span(0, third * W, -0.35, "\\tfrac{x}{3}", above=False)
    out += span(third * W, (third + quarter) * W, -0.35, "\\tfrac{x}{4}", above=False)
    out += span(0, (third + quarter) * W, -1.1, f"{TOTAL}", above=False)
    out += text(-0.3, 0.3, "$\\tfrac{x}{3} + \\tfrac{x}{4}$", anchor="east")
    return out

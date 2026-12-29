"""F12, Chapter 2, fig:meso-gnomon. The cut-and-paste moves of BM 13901 #1 in the reading of Hoyrup (2017),
pp. 40-41, for a general projection b: the rectangle x(x + b) is cut, its outer half is moved below the square,
and the gnomon is completed by the square (b/2)^2. The program checks the areas and the rule
x = sqrt((b/2)^2 + c) - b/2 on the numbers of the tablet."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# The numbers of the tablet: b = 1, c = 45' = 3/4, answer 30' = 1/2.
b_t, c_t = Fraction(1), Fraction(3, 4)
s_t = Fraction(1)  # the side of the completed square, 1
assert s_t * s_t == (b_t / 2) ** 2 + c_t and s_t - b_t / 2 == Fraction(1, 2)
assert Fraction(1, 2) ** 2 + b_t * Fraction(1, 2) == c_t

# The drawn proportions, distorted as in Hoyrup's figure 3.1.
X, B = 2.0, 1.2
H = B / 2
c = X * X + B * X
# The gnomon has the area c of the rectangle, and gnomon plus corner is the square of side x + b/2.
assert math.isclose(X * X + H * X + X * H, c)
assert math.isclose(c + H * H, (X + H) ** 2)

GX = 4.4  # left edge of the second panel

ALT = ("Two panels. On the left, a square of side x carries on its right a rectangle of width b, cut by a dashed "
       "line into two halves of width b over 2; the outer half is tinted. On the right, the tinted half lies "
       "below the square, so that square and two halves form a gnomon. The small square of side b over 2 in "
       "the lower right corner is dashed and tinted in another color; it completes a square of side x plus b "
       "over 2.")


@figure("f12-meso-gnomon", size=(4.8, 2.3), aspect="equal", alt=ALT)
def draw(cv):
    # Panel 1: the square and the rectangle of width b.
    y0 = H
    cv.region([(X + H, y0), (X + B, y0), (X + B, y0 + X), (X + H, y0 + X)], color="series1")
    cv.polygon([(0, y0), (X, y0), (X, y0 + X), (0, y0 + X)], color="ink", width=style.CURVE)
    cv.polygon([(X, y0), (X + B, y0), (X + B, y0 + X), (X, y0 + X)], color="ink", width=style.CURVE)
    cv.segment((X + H, y0), (X + H, y0 + X), color="muted", width=style.CTRL, dash="dashed")
    cv.label((0, y0 + X / 2), "x", pos="left")
    cv.label((X / 2, y0 + X), "x", pos="above")
    cv.label((X + H / 2, y0 + X), r"\tfrac{b}{2}", pos="above", size="footnotesize")
    cv.label((X + 1.5 * H, y0 + X), r"\tfrac{b}{2}", pos="above", size="footnotesize")
    # Panel 2: the gnomon and its corner.
    cv.region([(GX, 0), (GX + X, 0), (GX + X, H), (GX, H)], color="series1")
    cv.region([(GX + X, 0), (GX + X + H, 0), (GX + X + H, H), (GX + X, H)], color="series2")
    cv.polygon([(GX, H), (GX + X, H), (GX + X, H + X), (GX, H + X)], color="ink", width=style.CURVE)
    cv.polygon([(GX + X, H), (GX + X + H, H), (GX + X + H, H + X), (GX + X, H + X)], color="ink",
               width=style.CURVE)
    cv.polygon([(GX, 0), (GX + X, 0), (GX + X, H), (GX, H)], color="ink", width=style.CURVE)
    cv.polygon([(GX + X, 0), (GX + X + H, 0), (GX + X + H, H), (GX + X, H)], color="series2",
               width=style.VECTOR, dash="dashed")
    cv.label((GX, H + X / 2), "x", pos="left")
    cv.label((GX, H / 2), r"\tfrac{b}{2}", pos="left", size="footnotesize")
    cv.label((GX + X + H / 2, H + X), r"\tfrac{b}{2}", pos="above", size="footnotesize")
    cv.label((GX + X / 2, H + X / 2), "x^2", pos="center", size="footnotesize")
    cv.label((X / 2, y0 + X / 2), "x^2", pos="center", size="footnotesize")
    cv.label((GX + X + H, H / 2), r"(\tfrac{b}{2})^2", pos="right", color="series2", size="footnotesize")

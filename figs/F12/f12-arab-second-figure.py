"""F12, Chapter 6, fig:arab-second-figure. The second figure of al-Khwarizmi for x^2 + 10x = 39 (Rosen 1831, p. 16):
the square x^2, two rectangles of breadth 5 on two of its sides, and the corner square 5 times 5 that completes the
square of side x + 5. The program checks 39 + 25 = 64 and x = 3, and draws the areas in place of Rosen's letters."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

B, C = 10.0, 39.0
H = B / 2
X = math.sqrt(C + H * H) - H
assert math.isclose(X, 3.0) and math.isclose(X * X + 2 * H * X, C) and math.isclose((X + H) ** 2, 64.0)
S = X + H

ALT = ("A large square of side 8 is cut into four pieces. In the lower left is a square marked x squared with side 3. "
       "To its right and above it lie two rectangles 5 wide, each marked 5x, and the upper right corner is a square "
       "marked 25. The square x squared and the two rectangles are shaded and make 39.")


@figure("f12-arab-second-figure", size=(2.6, 2.6), aspect="equal", alt=ALT)
def draw(cv):
    cv.region([(0, 0), (X, 0), (X, X), (0, X)], color="series1")
    cv.region([(X, 0), (S, 0), (S, X), (X, X)], color="series2")
    cv.region([(0, X), (X, X), (X, S), (0, S)], color="series2")
    cv.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=style.CURVE)
    cv.segment((X, 0), (X, S), color="ink", width=style.VECTOR)
    cv.segment((0, X), (S, X), color="ink", width=style.VECTOR)
    cv.label((X / 2, X / 2), "x^2", pos="center")
    cv.label((X + H / 2, X / 2), "5x", pos="center")
    cv.label((X / 2, X + H / 2), "5x", pos="center")
    cv.label((X + H / 2, X + H / 2), "25", pos="center")
    cv.brace((0, S), (X, S), "x")
    cv.brace((X, S), (S, S), "5")

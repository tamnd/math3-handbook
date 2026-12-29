"""F12, Chapter 2, fig:meso-ybc7289. A schematic drawing of the tablet YBC 7289 after Fowler and Robson (1998), not
to scale: a square with its diagonals, the side number 30 and the diagonal numbers 1 24 51 10 and 42 25 35. The
program checks that 42;25,35 = 30 * 1;24,51,10 and that 1;24,51,10 is within 6.0e-7 of the square root of 2."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

V = Fraction(1) + Fraction(24, 60) + Fraction(51, 60 ** 2) + Fraction(10, 60 ** 3)
assert 30 * V == Fraction(42) + Fraction(25, 60) + Fraction(35, 60 ** 2)
assert math.isclose(float(V) - math.sqrt(2), -6.0e-7, abs_tol=0.05e-7)
assert V * V < 2 < (V + Fraction(1, 60 ** 3)) ** 2

S = 2.0  # side of the drawn square, rotated so that one diagonal is horizontal
H = S / math.sqrt(2)
LEFT, TOP, RIGHT, BOTTOM = (-H, 0.0), (0.0, H), (H, 0.0), (0.0, -H)
assert math.isclose(math.dist(LEFT, RIGHT), S * math.sqrt(2)) and math.isclose(math.dist(LEFT, TOP), S)

ALT = ("A square turned so that one diagonal is horizontal, inside a circle that stands for the round tablet. Both "
       "diagonals are drawn. The number 30 stands beside the upper left side. Just above the horizontal diagonal "
       "stand the digits 1 24 51 10, and just below it the digits 42 25 35.")


@figure("f12-meso-ybc7289", size=(2.6, 2.4), aspect="equal", alt=ALT)
def draw(c):
    c.circle((0, 0), 1.25 * H + 0.35, color="muted", width=style.CTRL, dash="dashed")
    c.polygon([LEFT, TOP, RIGHT, BOTTOM], color="ink", width=style.CURVE)
    c.segment(LEFT, RIGHT, color="ink", width=style.VECTOR)
    c.segment(TOP, BOTTOM, color="ink", width=style.VECTOR)
    c.text(((LEFT[0] + TOP[0]) / 2, (LEFT[1] + TOP[1]) / 2), "30", pos="above left", size="footnotesize")
    c.text((0.0, 0.0), "1 24 51 10", pos="above", color="accent", size="footnotesize", halo=True)
    c.text((0.0, 0.0), "42 25 35", pos="below", color="accent", size="footnotesize", halo=True)

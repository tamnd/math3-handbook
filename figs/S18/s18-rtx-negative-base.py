"""S18, Chapter 2, fig:rtx-negative-base (05-rtx-rational.md).

Two paths from -8. Above: the cube root gives -2. Below: the square gives 64, and the sixth root of 64 is 2.
The exponents 1/3 and 2/6 are equal, but the paths end at -2 and at 2.
"""
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint

assert Fr(1, 3) == Fr(2, 6)
assert (-2) ** 3 == -8 and (-8) ** 2 == 64 and 2 ** 6 == 64


def machine(c, x0, x1, y, words):
    mid = (x0 + x1) / 2
    w = 0.9
    c.rounded_rect(mid - w, y - 0.3, mid + w, y + 0.3, 0.1, fill=tint("accent", 0.8), color="accent")
    c.text((mid, y), words)
    c.arrow((x0 + 0.4, y), (mid - w - 0.05, y), color="muted")
    c.arrow((mid + w + 0.05, y), (x1 - 0.4, y), color="muted")


@figure("s18-rtx-negative-base", size=(FULL, 1.9), aspect="equal", alt="Two paths start at -8. The upper path goes through a cube root machine and ends at -2. The lower path goes through a square machine to 64 and then a sixth root machine, and ends at 2.")
def negative_base(c):
    c.label((0, 0.6), "-8", pos="center")
    c.path([(0.25, 0.75), (0.5, 1.1)], color="muted")
    c.path([(0.25, 0.45), (0.5, 0.0)], color="muted")
    machine(c, 0.1, 6.6, 1.1, "cube root")
    c.label((6.6, 1.1), "-2", pos="center", color="accent")
    machine(c, 0.1, 3.45, 0.0, "square")
    c.label((3.45, 0.0), "64", pos="center")
    machine(c, 3.45, 6.6, 0.0, "sixth root")
    c.label((6.6, 0.0), "2", pos="center", color="accent")
    c.label((7.0, 1.1), r"\text{exponent } \tfrac{1}{3}", pos="right", color="muted")
    c.label((7.0, 0.0), r"\text{exponent } \tfrac{2}{6}", pos="right", color="muted")

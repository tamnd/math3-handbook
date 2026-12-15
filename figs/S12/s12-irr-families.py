"""S12, Chapter 8, fig:irr-families. The families of real numbers as nested boxes: the real numbers around all; on
the left the rational numbers, which contain the integers, which contain the whole numbers; on the right the
irrational numbers. Each box holds a few examples.

Method: the boxes are rounded rectangles placed by hand. The code checks each example: the rational ones as exact
fractions (0.25 = 1/4, sqrt(9) = 3), and for the roots sqrt(n) on the irrational side, that n is not a square.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import DARK, LIGHT, MID, is_square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert F("0.25") == F(1, 4) and is_square(9) and not is_square(2) and not is_square(40)


@figure("s12-irr-families", size=(WIDE, 2.1), alt="A large box labelled real numbers. On its left a box labelled rational numbers with 0.25 and one third; inside it a box labelled integers with minus 5; inside that a box labelled whole numbers with 0 and root 9 equals 3. On the right a box labelled irrational numbers with root 2, root 40, 1 plus root 2 and pi.")
def families(c):
    c.rounded_rect(0, 0, 10, 5, 0.3, color="ink", width=0.8)
    c.text((5, 4.65), "real numbers")
    c.rounded_rect(0.3, 0.3, 6.4, 4.2, 0.3, color="ink", width=0.6, fill=LIGHT)
    c.text((3.35, 3.85), "rational numbers", size="footnotesize")
    c.rounded_rect(0.6, 0.6, 4.6, 3.4, 0.3, color="ink", width=0.6, fill=MID)
    c.text((2.6, 3.05), "integers", size="footnotesize")
    c.rounded_rect(0.9, 0.9, 3.4, 2.6, 0.3, color="ink", width=0.6, fill=DARK)
    c.text((2.15, 2.25), "whole numbers", size="footnotesize", color="white")
    c.label((2.15, 1.4), r"0 \quad \sqrt{9} = 3", pos="center", color="white")
    c.label((4.0, 1.4), "-5", pos="center")
    c.label((5.5, 2.4), r"0.25", pos="center")
    c.label((5.5, 1.3), r"\tfrac{1}{3}", pos="center")
    c.rounded_rect(6.7, 0.3, 9.7, 4.2, 0.3, color="accent", width=0.8)
    c.text((8.2, 3.85), "irrational numbers", size="footnotesize")
    c.label((7.5, 2.8), r"\sqrt{2}", pos="center", color="accent")
    c.label((8.9, 2.8), r"\pi", pos="center", color="accent")
    c.label((7.5, 1.4), r"\sqrt{40}", pos="center", color="accent")
    c.label((8.9, 1.4), r"1 + \sqrt{2}", pos="center", color="accent")

"""S5, Chapter 1, fig:parts-two-pizzas. Half of a small pizza and half of a large pizza, drawn at one scale: (a) a
pizza of radius 10 cm, (b) a pizza of radius 16 cm, each cut into 2 equal halves with one half shaded.

Method: the two panels share one scale; the program computes the area of each half and checks that the large half is
more than twice the small half (16 x 16 = 256 is more than 2 x 10 x 10 = 200).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, pie  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R_SMALL, R_LARGE = 10, 16          # cm
SCALE = 0.075                      # drawing units for each centimetre
half = [math.pi * r * r / 2 for r in (R_SMALL, R_LARGE)]
assert half[1] > 2 * half[0]


@figure("s5-parts-two-pizzas", size=(FULL, 2.6), panels=2, ratios=(1, 1.6), share=True, alt="A small round pizza and a large round pizza, each cut into two equal halves with one half shaded. The shaded half of the large pizza is much bigger.")
def two_pizzas(a, b):
    for k, r, name in ((a, R_SMALL, "Kim's pizza"), (b, R_LARGE, "Ben's pizza")):
        kid(k)
        pie(k, 2, 1, r=r * SCALE)
        k.caption = name

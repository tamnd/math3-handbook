"""S5, Chapter 1, fig:parts-quarter-three-ways. One quarter in three pictures: (a) a round pizza cut into 4 equal
slices with 1 slice shaded, (b) a strip cut into 4 equal parts with 1 part shaded, (c) a square cut into 2 rows of 2
equal squares with 1 small square shaded.

Method: each shape is cut into 4 equal parts by the helpers of _s5, and one part is shaded.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, pie, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


@figure("s5-parts-quarter-three-ways", size=(FULL, 1.5), panels=3, ratios=(1, 1.9, 1), share=True, alt="One quarter three times: one of four equal slices of a round pizza, one of four equal parts of a strip, and one of four equal small squares in a square.")
def quarter(a, b, c):
    for k in (a, b, c):
        kid(k)
        k.caption = ""
    pie(a, 4, 1, r=0.9)
    strip(b, 4, 1, at=(0, -0.4), length=3.6, h=0.8)
    square(c, 2, 2, shade={(0, 0)}, at=(-0.9, -0.9), w=1.8)

"""S12, Chapter 7, fig:sqr-opening. Two square gardens drawn to the same scale: (a) a garden of 49 square metres,
cut into squares of one metre, with a side of 7 m; (b) a garden of 40 square metres, whose side is not a whole
number of metres.

Method: the side of (a) is the whole number 7 with 7^2 = 49. The side of (b) is computed as 40 ** 0.5, and the code
checks that it lies between 6 and 7, so that the reader sees a side a little shorter than the side of (a).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import LIGHT, MID, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

S49 = 7
S40 = 40 ** 0.5
assert S49 * S49 == 49
assert 6 < S40 < 7 and abs(S40 * S40 - 40) < 1e-9


@figure("s12-sqr-opening", size=(WIDE, 2.6), panels=2, share=True, alt="Two square gardens. The first has an area of 49 square metres and is cut into 49 squares of one metre; its side is 7 metres. The second has an area of 40 square metres, and its side is marked with a question mark.")
def opening(a, b):
    square(a, 0, 0, S49, fill=LIGHT, grid=1.0)
    a.label((S49 / 2, S49 / 2), r"49\ \text{m}^2", pos="center", size="large", halo=True)
    a.label((S49 / 2, 0), r"7\ \text{m}", pos="below")
    a.caption = "49 square metres"

    square(b, 0, 0, S40, fill=MID)
    b.label((S40 / 2, S40 / 2), r"40\ \text{m}^2", pos="center", size="large")
    b.label((S40 / 2, 0), "?", pos="below", size="large")
    b.label((S40, S40 / 2), "?", pos="right", size="large")
    b.caption = "40 square metres"

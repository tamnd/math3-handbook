"""S6, Chapter 8, fig:metric-story. A bar model for Kim's ribbon of 2 m. She cuts a piece of 0.75 m and a piece of
85 cm; the rest is the unknown piece. All three parts are drawn in centimetres: 75, 85 and 40.

Method: the parts are computed in centimetres from the story (200 - 75 - 85 = 40) and drawn with bar_model(); an assert
checks the sum.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOTAL, A, B = 200, 75, 85
REST = TOTAL - A - B
assert REST == 40 and A + B + REST == TOTAL


@figure("s6-metric-story", size=(WIDE, 1.3), alt="A bar of 2 metres in three parts: 0.75 metres, 85 centimetres and an unknown rest.")
def story(c):
    kid(c)
    bar_model(c, [A, B, REST], labels=[r"0.75\ \text{m}", r"85\ \text{cm}", "?"], unit=0.045, h=0.75, shade=(0, 1),
              total=r"2\ \text{m}")

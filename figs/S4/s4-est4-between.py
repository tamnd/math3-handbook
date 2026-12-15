"""S4, Chapter 11, fig:s4-est4-between. 38 x 24 between two easy products, drawn as rectangles to scale: the
rectangle 30 by 20 (600) fits inside the rectangle 38 by 24 (912), and that fits inside the rectangle 40 by 30
(1200).

Method: the three rectangles share their lower left corner, with one unit as 0.055 in; the code checks
30 <= 38 <= 40 and 20 <= 24 <= 30, so 600 <= 912 <= 1200.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 30 <= 38 <= 40 and 20 <= 24 <= 30 and 30 * 20 <= 38 * 24 <= 40 * 30
U = 0.055


@figure("s4-est4-between", size=(FULL * 0.8, 2.2), alt="Three rectangles with the same lower left corner. The smallest is 30 by 20, which is 600. Around it is the rectangle 38 by 24, which is 912. Around that is the rectangle 40 by 30, which is 1200.")
def between(c):
    kid(c)
    rect(c, 0, 0, 40 * U, 30 * U, fill="white", dash="dashed", width=0.7)
    rect(c, 0, 0, 38 * U, 24 * U, fill=LIGHT, width=0.8)
    rect(c, 0, 0, 30 * U, 20 * U, fill=FILL, label="30 \\times 20 = 600", size="small")
    c.label((34 * U, 22 * U), "38 \\times 24", pos="center", size="small")
    c.label((20 * U, 27 * U), "40 \\times 30 = 1200", pos="center", size="small")
    for v in (20, 24, 30):
        c.label((0, v * U), str(v), pos="left", size="scriptsize", gap=1.2)
    for v in (30, 38, 40):
        c.label((v * U, 0), str(v), pos="below", size="scriptsize", gap=1.2)

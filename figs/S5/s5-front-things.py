"""S5, front matter, fig:front-things. Four paper strips of 24 cm: one whole, and one folded into halves, one into
quarters and one into thirds. Each fold is a dashed line, and each part has its length in centimetres.

Method: the fold lines of a strip in n parts are at 24 k / n cm for k = 1 to n - 1; the program checks that each
part has a whole number of centimetres.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CM = 24
SCALE = 0.25   # drawing units for each centimetre
H = 0.75


@figure("s5-front-things", size=(FULL, 2.4), alt="Four paper strips of the same length; the second has one fold in the middle, the third has three folds, the fourth has two folds.")
def things(c):
    kid(c, "normalsize")
    for row, n in enumerate((1, 2, 4, 3)):
        y = -row * 1.15
        assert CM % n == 0
        rect(c, 0, y, CM * SCALE, y + H, fill="white", width=1.0)
        for k in range(1, n):
            x = CM * k / n * SCALE
            c.segment((x, y), (x, y + H), color="accent", width=1.0, dash="dashed")
        for k in range(n):
            xm = (CM * k / n + CM / n / 2) * SCALE
            c.text((xm, y + H / 2), f"{CM // n} cm")
        c.text((-0.3, y + H / 2), ["one whole", "halves", "quarters", "thirds"][row], pos="left")

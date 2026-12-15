"""S5, Chapter 1, fig:parts-fold. Three paper strips of the same length: (top) not folded, (middle) folded once, so
the fold cuts it into 2 equal parts, (bottom) folded twice, so the folds cut it into 4 equal parts. One part of each
folded strip is shaded.

Method: one fold puts the end on the end, so it is at half the length; a second fold halves each half. The program
computes the folds as halves of halves and checks that the parts are equal.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.0, 0.7


def folds(times):
    cuts = [F(0), F(1)]
    for _ in range(times):
        cuts = sorted(set(cuts) | {(cuts[i] + cuts[i + 1]) / 2 for i in range(len(cuts) - 1)})
    return cuts


@figure("s5-parts-fold", size=(FULL, 1.9), alt="Three paper strips of the same length. The second has one fold in the middle and one half shaded. The third has three folds and one quarter shaded.")
def fold(c):
    kid(c)
    for row, times in enumerate((0, 1, 2)):
        y = -row * 1.1
        cuts = folds(times)
        n = len(cuts) - 1
        assert n == 2 ** times and len({cuts[i + 1] - cuts[i] for i in range(n)}) == 1
        rect(c, 0, y, L * float(cuts[1]), y + H, fill=SHADE if times else "white")
        rect(c, 0, y, L, y + H, fill=None, width=1.0)
        for x in cuts[1:-1]:
            c.segment((L * float(x), y), (L * float(x), y + H), color="accent", width=1.0, dash="dashed")
        c.text((L + 0.3, y + H / 2), ["not folded", "folded once", "folded twice"][row], pos="right")

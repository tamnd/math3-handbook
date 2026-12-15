"""S5, Chapter 3, fig:equiv-cut-again. Three strips of the same length: 3/4 shaded; each quarter cut into 2 (6/8); each
quarter cut into 3 (9/12). The shaded part is the same length each time.

Method: strip j cuts each of the 4 parts into k = 1, 2, 3 pieces and shades 3k of 4k; the program checks 3k/4k = 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H, GAP = 7.0, 0.7, 1.15
KS = [1, 2, 3]
assert all(F(3 * k, 4 * k) == F(3, 4) for k in KS)


@figure("s5-equiv-cut-again", size=(FULL, 3.0), alt="Three strips of the same length, one over the other. The top strip has 4 parts with 3 shaded. In the middle strip each part is cut into 2, so 6 of 8 parts are shaded. In the bottom strip each part is cut into 3, so 9 of 12 parts are shaded. The shaded part has the same length in all three.")
def cut_again(c):
    kid(c)
    for j, k in enumerate(KS):
        y = (len(KS) - 1 - j) * GAP
        strip(c, 4 * k, shade=3 * k, at=(0, y), length=L, h=H)
        for q in range(1, 4):
            x = q * L / 4
            c.segment((x, y), (x, y + H), color="ink", width=1.3)
        c.label((L + 0.3, y + H / 2), f"{fr(3 * k, 4 * k)}", pos="right")

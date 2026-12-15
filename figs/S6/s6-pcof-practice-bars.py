"""S6, Chapter 10, fig:pcof-practice-bars. Three bars for an exercise. (a) A bar for 120 cut into 4 equal parts, 1
shaded. (b) A bar for 90 cut into 10 equal parts, 3 shaded. (c) A bar for 50 cut into 5 equal parts, 2 shaded.

Method: bar_model() with equal parts and the total over each bar; the asserts check the answers 25 % of 120 = 30,
30 % of 90 = 27 and 40 % of 50 = 20.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BARS = [("(a)", 120, 4, 1), ("(b)", 90, 10, 3), ("(c)", 50, 5, 2)]
ANS = [F(k, n) * w for _, w, n, k in BARS]
assert ANS == [30, 27, 20]
assert [F(k, n) * 100 for _, _, n, k in BARS] == [25, 30, 40]
L, H = 4.0, 0.55


@figure("s6-pcof-practice-bars", size=(WIDE, 2.4), alt="Three bars. A bar for 120 in 4 parts with 1 shaded. A bar for 90 in 10 parts with 3 shaded. A bar for 50 in 5 parts with 2 shaded.")
def practice(c):
    kid(c)
    for i, (name, w, n, k) in enumerate(BARS):
        y = -i * 1.3
        bar_model(c, [1] * n, at=(0.0, y), unit=L / n, h=H, shade=set(range(k)), total=str(w), size="normalsize")
        c.text((-0.2, y + H / 2), name, pos="left")

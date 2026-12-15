"""S6, Chapter 10, fig:pcof-quarters. Three bars, each for a tank of 80 L cut into 4 equal parts of 20 L. (a) 2 parts
are shaded: 50 % of 80 L is 40 L. (b) 1 part: 25 % is 20 L. (c) 3 parts: 75 % is 60 L.

Method: bar_model() three times with 4 parts of 20; for each, the assert checks that k quarters of 80 is the percent
25 k of 80.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WHOLE = 80
CASES = [("(a)", 2, 50), ("(b)", 1, 25), ("(c)", 3, 75)]
for _, k, p in CASES:
    assert F(k, 4) * WHOLE == F(p, 100) * WHOLE
U = 0.032
GAP = 1.0


@figure("s6-pcof-quarters", size=(WIDE, 1.6), alt="Three bars of 80 litres, each cut into 4 parts of 20 litres. The first has 2 parts shaded, 40 litres. The second has 1 part shaded, 20 litres. The third has 3 parts shaded, 60 litres.")
def quarters(c):
    kid(c)
    for i, (name, k, p) in enumerate(CASES):
        x0 = i * (WHOLE * U + GAP)
        bar_model(c, [WHOLE / 4] * 4, at=(x0, 0.0), unit=U, h=0.6, shade=set(range(k)), total="80 \\text{ L}",
                  under=[(0, k, "%d\\,\\%% = %d \\text{ L}" % (p, k * WHOLE // 4))], size="normalsize")
        c.text((x0 + WHOLE * U / 2, 1.45), name, pos="center")

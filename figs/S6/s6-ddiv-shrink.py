"""S6, Chapter 6, fig:ddiv-shrink. The quotient 3 / d for d = 3, 1.5, 1, 0.5 and 0.25, drawn as bars: 1, 2, 3, 6 and
12. A dashed line marks 3, the number that we divide. The bars pass the line when d is less than 1.

Method: each bar length is 3 / d, computed as a Fraction; the program checks which bars pass 3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import GREY, SHADE, dec, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 3
DS = [F(3), F(3, 2), F(1), F(1, 2), F(1, 4)]
QS = [N / d for d in DS]
assert QS == [1, 2, 3, 6, 12]
assert [q > N for q in QS] == [d < 1 for d in DS]
U, H = 0.42, 0.42


@figure("s6-ddiv-shrink", size=(FULL, 2.2), alt="Five bars for 3 divided by 3, 1.5, 1, 0.5 and 0.25. Their lengths are 1, 2, 3, 6 and 12. A dashed line at 3 shows that the last two bars are longer than 3.")
def shrink(c):
    kid(c)
    for i, (d, q) in enumerate(zip(DS, QS)):
        y = -i * (H + 0.18)
        c.label((-0.15, y + H / 2), f"3 \\div {dec(d)}", pos="left", size="normalsize")
        rect(c, 0, y, float(q) * U, y + H, fill=SHADE if q > N else GREY)
        c.label((float(q) * U + 0.1, y + H / 2), str(q), pos="right", size="normalsize")
    c.segment((N * U, H + 0.2), (N * U, -4 * (H + 0.18) - 0.1), color="ink", width=0.8, dash="dashed")
    c.label((N * U, H + 0.2), "3", pos="above", size="normalsize")

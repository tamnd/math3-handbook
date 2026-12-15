"""S5, Chapter 6, fig:common-difference-bar. A bar model in tenths of a litre: Lan's bottle has 1/2 litre (5 tenths)
and Kim's bottle has 1/5 litre (2 tenths). A brace under the end of Lan's bar marks the difference, 3 tenths.

Method: the bars are measured in tenths; the program checks 1/2 = 5/10, 1/5 = 2/10 and the difference 3/10.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, fr, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 0.62
LAN, KIM = F(1, 2), F(1, 5)
assert LAN == F(5, 10) and KIM == F(2, 10) and LAN - KIM == F(3, 10)


@figure("s5-common-difference-bar", size=(FULL, 2.0), alt="Two bars cut into tenths. Lan's bar has 5 tenths, all shaded. Kim's bar under it has 2 tenths. A brace under the last 3 tenths of Lan's bar, past the end of Kim's bar, is marked with a question mark.")
def difference_bar(c):
    kid(c)
    bar_model(c, [1] * 5, at=(1.6, 0), unit=U, shade=range(5), total=fr(LAN) + "\\text{ litre}")
    xs = bar_model(c, [1] * 2, at=(1.6, -1.1), unit=U, shade=())
    c.brace((1.6 + 5 * U, -1.1 - 0.1), (1.6 + 2 * U, -1.1 - 0.1), "?")
    c.segment((1.6 + 2 * U, -1.1), (1.6 + 2 * U, 0.7), color="accent", width=0.8, dash="dashed")
    c.text((1.4, 0.35), "Lan", pos="left")
    c.text((1.4, -0.75), "Kim", pos="left")
    c.label((1.6 + 2 * U + 0.15, -0.75), fr(KIM) + "\\text{ litre}", pos="right")

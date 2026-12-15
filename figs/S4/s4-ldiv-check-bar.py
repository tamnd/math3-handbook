"""S4, Chapter 6, fig:s4-ldiv-check-bar. A bar for 757 cut into 4 equal parts of 189 and a small part of 1, the
remainder. The brace over the bar says 757. The parts are not to scale.

Method: divmod(757, 4) gives the parts; the program checks that 4 x 189 + 1 = 757 and that the remainder is less
than 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, MID, check  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

from mhb.figlib.school import bar  # noqa: E402

Q, R = divmod(757, 4)
check("parts", (Q, R), (189, 1))
assert 4 * Q + R == 757 and R < 4


@figure("s4-ldiv-check-bar", size=(FULL, 1.2), alt="A bar for 757 cut into four equal parts of 189 and one small part of 1.")
def check_bar(c):
    kid(c)
    bar(c, [1, 1, 1, 1, 0.2], labels=[str(Q)] * 4 + [str(R)], unit=1.1, h=0.55,
        fills=[LIGHT] * 4 + [MID], total="757")

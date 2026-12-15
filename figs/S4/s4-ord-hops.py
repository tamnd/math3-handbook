"""S4, Chapter 7, fig:s4-ord-hops. Take away 5 and then 3 from 20 on the number line: two hops back above the line,
20 to 15 to 12; one long hop back of 5 + 3 = 8 over them lands on the same number, 12.

Method: the stops of the hops are computed from 20, 5 and 3; the code checks that 20 - 5 - 3 = 20 - (5 + 3) = 12 and
that 20 - (5 - 3) = 18 is a different number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import value  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import jumps, kid  # noqa: E402

A, B, C = 20, 5, 3
UP = [A, A - B, A - B - C]
assert UP[-1] == value(["20", "-", "5", "-", "3"]) == value(["20", "-", "(", "5", "+", "3", ")"]) == 12
assert value(["20", "-", "(", "5", "-", "3", ")"]) == 18
U = 0.42


@figure("s4-ord-hops", size=(WIDE, 1.9), alt="A number line from 10 to 20. Above the line, a hop back of 5 from 20 to 15 and a hop back of 3 from 15 to 12. Over these, one long hop back of 8 from 20 to 12.")
def hops(c):
    kid(c)
    c.number_line(10 * U, 20 * U, step=U, labels=False)
    for k in range(10, 21):
        c.label((k * U, 0), str(k), pos="below", size="normalsize", gap=3)
    jumps(c, [x * U for x in UP], labels=["-5", "-3"], height=0.5)
    jumps(c, [A * U, UP[-1] * U], labels=["-8"], height=1.15)
    for x in (A, UP[-1]):
        c.point((x * U, 0), color="accent", r=2.2)
